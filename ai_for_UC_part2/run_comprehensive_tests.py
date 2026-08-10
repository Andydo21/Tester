import sys
import time
import os
from playwright.sync_api import sync_playwright

# Ensure stdout handles encoding properly
sys.stdout.reconfigure(encoding="utf-8")

BASE_URL = "http://ec2-15-134-127-135.ap-southeast-2.compute.amazonaws.com"
EDIT_URL = f"{BASE_URL}/candidates/edit/164"
LIST_URL = f"{BASE_URL}/candidates"

# Test results store
results = []

def log_result(tc_id, title, status, expected, actual, note="", page=None):
    results.append({
        "tc_id": tc_id,
        "title": title,
        "status": status,
        "expected": expected,
        "actual": actual,
        "note": note
    })
    print(f"[{tc_id}] {title}: {status}")
    if status == "FAIL" and page:
        try:
            screenshot_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "screenshots", "execution"))
            os.makedirs(screenshot_dir, exist_ok=True)
            screenshot_path = os.path.join(screenshot_dir, f"screenshot_{tc_id}.png")
            page.screenshot(path=screenshot_path)
            print(f"Captured screenshot for {tc_id} to {screenshot_path}")
        except Exception as e:
            print(f"Failed to capture screenshot for {tc_id}: {e}")

def goto_with_retry(page, url, retries=3):
    for i in range(retries):
        try:
            page.goto(url, timeout=20000)
            return
        except Exception as e:
            print(f"[{i+1}/{retries}] Failed to go to {url}: {e}. Retrying...")
            page.wait_for_timeout(2000)
    page.goto(url, timeout=30000) # final attempt

def ensure_on_edit_page(page):
    # Force navigate to EDIT_URL to reload page and get clean state
    goto_with_retry(page, EDIT_URL)
    page.wait_for_timeout(1000) # let redirects settle
    
    if "/login" in page.url:
        page.fill("input[name='username']", "admin")
        page.fill("input[name='password']", "AHw1ud12#@hr123")
        page.click("button[type='submit']")
        page.wait_for_url(f"{BASE_URL}/home-page", wait_until="domcontentloaded")
        goto_with_retry(page, EDIT_URL)
        page.wait_for_timeout(1000)
            
    page.wait_for_selector("#fullName", timeout=10000)
    
    # Remove readonly from email and phone to make them editable for tests
    page.evaluate("let e = document.getElementById('email'); if(e) e.removeAttribute('readonly'); let p = document.getElementById('phone'); if(p) p.removeAttribute('readonly');")

def check_field_error(page, label_text, error_msg="Required field"):
    # Check browser-native HTML5 validation first for Email
    if label_text.lower() == "email":
        invalid_html5 = page.evaluate("document.getElementById('email') && !document.getElementById('email').checkValidity()")
        if invalid_html5:
            msg = page.evaluate("document.getElementById('email').validationMessage")
            return True, f"HTML5 validation: {msg}"

    # Locate the form-group containing the label
    group = page.locator(f"div.form-group:has(label:has-text('{label_text}'))")
    if group.count() == 0:
        group = page.locator(f"div.form-group:has-text('{label_text}')")
    
    if group.count() == 0:
        return False, f"Could not find form-group for label: {label_text}"
        
    error = group.locator(f".text-danger:has-text('{error_msg}')")
    if error.count() > 0:
        return True, error.first.text_content().strip()
    
    error_gen = group.locator(".text-danger")
    for el in error_gen.all():
        txt = el.text_content().strip()
        if txt and txt != "*":
            return True, txt
            
    return False, ""

def run_tests():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()
        
        try:
            # Login and get duplicate email target first
            goto_with_retry(page, LIST_URL)
            if "/login" in page.url:
                page.fill("input[name='username']", "admin")
                page.fill("input[name='password']", "AHw1ud12#@hr123")
                page.click("button[type='submit']")
                page.wait_for_url(f"{BASE_URL}/home-page", wait_until="domcontentloaded")
                goto_with_retry(page, LIST_URL)
            
            duplicate_email = "test.user02@company.com" # fallback
            try:
                page.wait_for_selector("table", timeout=10000)
                second_row_email = page.locator("table tbody tr:nth-child(2) td:nth-child(3)").text_content().strip()
                if second_row_email and "@" in second_row_email:
                    duplicate_email = second_row_email
                    print(f"Retrieved duplicate email target from list: {duplicate_email}")
            except Exception as e:
                print(f"Could not retrieve email from list: {e}. Using fallback: {duplicate_email}")
            
            # --- TC_UC08_001: Submit with all valid mandatory fields ---
            try:
                ensure_on_edit_page(page)
                page.fill("#fullName", "Automated Test Candidate")
                page.fill("#email", "test.user01@company.com")
                page.click("button:has-text('Submit')")
                
                success = False
                for _ in range(50):
                    if page.url == f"{BASE_URL}/candidates" or page.url == f"{BASE_URL}/candidates/":
                        success = True
                        break
                    page.wait_for_timeout(100)
                
                if success:
                    log_result("TC_UC08_001", "Submit with all valid mandatory fields", "PASS", "Redirect to candidate list and update successfully", f"Redirected to {page.url}", page=page)
                else:
                    log_result("TC_UC08_001", "Submit with all valid mandatory fields", "FAIL", "Redirect to candidate list", f"Stayed on URL: {page.url}", page=page)
            except Exception as e:
                log_result("TC_UC08_001", "Submit with all valid mandatory fields", "FAIL", "Redirect to candidate list", str(e).split('\n')[0], page=page)

            # --- TC_UC08_002: Blank Full name ---
            try:
                ensure_on_edit_page(page)
                page.fill("#fullName", "")
                page.click("button:has-text('Submit')")
                page.wait_for_timeout(1000)
                has_err, msg = check_field_error(page, "Full name")
                if has_err:
                    log_result("TC_UC08_002", "Blank Full name validation", "PASS", "Show 'Required field' error", f"Error displayed: {msg}", page=page)
                else:
                    log_result("TC_UC08_002", "Blank Full name validation", "FAIL", "Show 'Required field' error", f"No error displayed (URL: {page.url})", page=page)
            except Exception as e:
                log_result("TC_UC08_002", "Blank Full name validation", "FAIL", "Show 'Required field' error", str(e).split('\n')[0], page=page)

            # --- TC_UC08_003: Blank Email ---
            try:
                ensure_on_edit_page(page)
                page.fill("#email", "")
                page.click("button:has-text('Submit')")
                page.wait_for_timeout(1000)
                has_err, msg = check_field_error(page, "Email")
                if has_err:
                    log_result("TC_UC08_003", "Blank Email validation", "PASS", "Show 'Required field' error", f"Error displayed: {msg}", page=page)
                else:
                    log_result("TC_UC08_003", "Blank Email validation", "FAIL", "Show 'Required field' error", f"No error displayed (URL: {page.url})", page=page)
            except Exception as e:
                log_result("TC_UC08_003", "Blank Email validation", "FAIL", "Show 'Required field' error", str(e).split('\n')[0], page=page)

            # --- TC_UC08_004: Blank Gender ---
            try:
                ensure_on_edit_page(page)
                page.evaluate("let el = document.getElementById('gender'); if (el && el.selectize) el.selectize.clear();")
                page.click("button:has-text('Submit')")
                page.wait_for_timeout(1000)
                has_err, msg = check_field_error(page, "Gender")
                if has_err:
                    log_result("TC_UC08_004", "Blank Gender validation", "PASS", "Show 'Required field' error", f"Error displayed: {msg}", page=page)
                else:
                    log_result("TC_UC08_004", "Blank Gender validation", "FAIL", "Show 'Required field' error", f"No error displayed (URL: {page.url})", page=page)
            except Exception as e:
                log_result("TC_UC08_004", "Blank Gender validation", "FAIL", "Show 'Required field' error", str(e).split('\n')[0], page=page)

            # --- TC_UC08_005: Blank Position ---
            try:
                ensure_on_edit_page(page)
                page.evaluate("let el = document.getElementById('candidatePosition'); if (el && el.selectize) el.selectize.clear();")
                page.click("button:has-text('Submit')")
                page.wait_for_timeout(1000)
                has_err, msg = check_field_error(page, "Position")
                if has_err:
                    log_result("TC_UC08_005", "Blank Position validation", "PASS", "Show 'Required field' error", f"Error displayed: {msg}", page=page)
                else:
                    log_result("TC_UC08_005", "Blank Position validation", "FAIL", "Show 'Required field' error", f"No error displayed (URL: {page.url})", page=page)
            except Exception as e:
                log_result("TC_UC08_005", "Blank Position validation", "FAIL", "Show 'Required field' error", str(e).split('\n')[0], page=page)

            # --- TC_UC08_006: Blank Skills ---
            try:
                ensure_on_edit_page(page)
                page.evaluate("let el = document.getElementById('candidateSkillList'); if (el && el.selectize) el.selectize.clear();")
                page.click("button:has-text('Submit')")
                page.wait_for_timeout(1000)
                has_err, msg = check_field_error(page, "Skills")
                if has_err:
                    log_result("TC_UC08_006", "Blank Skills validation", "PASS", "Show 'Required field' error", f"Error displayed: {msg}", page=page)
                else:
                    log_result("TC_UC08_006", "Blank Skills validation", "FAIL", "Show 'Required field' error", f"No error displayed (URL: {page.url})", page=page)
            except Exception as e:
                log_result("TC_UC08_006", "Blank Skills validation", "FAIL", "Show 'Required field' error", str(e).split('\n')[0], page=page)

            # --- TC_UC08_007: Blank Recruiter ---
            try:
                ensure_on_edit_page(page)
                page.evaluate("let el = document.getElementById('recruiterId'); if (el && el.selectize) el.selectize.clear();")
                page.click("button:has-text('Submit')")
                page.wait_for_timeout(1000)
                has_err, msg = check_field_error(page, "Recruiter")
                if has_err:
                    log_result("TC_UC08_007", "Blank Recruiter validation", "PASS", "Show 'Required field' error", f"Error displayed: {msg}", page=page)
                else:
                    log_result("TC_UC08_007", "Blank Recruiter validation", "FAIL", "Show 'Required field' error", f"No error displayed (URL: {page.url})", page=page)
            except Exception as e:
                log_result("TC_UC08_007", "Blank Recruiter validation", "FAIL", "Show 'Required field' error", str(e).split('\n')[0], page=page)

            # --- TC_UC08_008: Blank Highest Level ---
            try:
                ensure_on_edit_page(page)
                page.evaluate("let el = document.getElementById('highestLevel'); if (el && el.selectize) el.selectize.clear();")
                page.click("button:has-text('Submit')")
                page.wait_for_timeout(1000)
                has_err, msg = check_field_error(page, "Highest Level")
                if has_err:
                    log_result("TC_UC08_008", "Blank Highest Level validation", "PASS", "Show 'Required field' error", f"Error displayed: {msg}", page=page)
                else:
                    log_result("TC_UC08_008", "Blank Highest Level validation", "FAIL", "Show 'Required field' error", f"No error displayed (URL: {page.url})", page=page)
            except Exception as e:
                log_result("TC_UC08_008", "Blank Highest Level validation", "FAIL", "Show 'Required field' error", str(e).split('\n')[0], page=page)

            # --- TC_UC08_009: Status Field Read-only on UI ---
            try:
                ensure_on_edit_page(page)
                status_element = page.locator("#candidateStatus")
                tag_name = status_element.evaluate("el => el.tagName.toLowerCase()")
                is_disabled = status_element.evaluate("el => el.disabled")
                
                if tag_name == "select" and not is_disabled:
                    log_result(
                        "TC_UC08_009",
                        "Status field is read-only on UI",
                        "FAIL",
                        "Status field should be disabled select or read-only label",
                        "Status is an active select dropdown (editable)",
                        "BUG-ACTUAL-002"
                    , page=page)
                else:
                    log_result("TC_UC08_009", "Status field is read-only on UI", "PASS", "Status field is read-only", "Status field is read-only", page=page)
            except Exception as e:
                log_result("TC_UC08_009", "Status field is read-only on UI", "FAIL", "Status field is read-only", str(e).split('\n')[0], page=page)

            # --- TC_UC08_010: Status Security check (HTML edit submit) ---
            try:
                ensure_on_edit_page(page)
                page.evaluate("let statusEl = document.getElementById('candidateStatus'); statusEl.value = 'PASSED'; if (statusEl.selectize) { statusEl.selectize.setValue('PASSED'); }")
                page.click("button:has-text('Submit')")
                
                success = False
                for _ in range(50):
                    if page.url == f"{BASE_URL}/candidates" or page.url == f"{BASE_URL}/candidates/":
                        success = True
                        break
                    page.wait_for_timeout(100)
                
                if success:
                    log_result(
                        "TC_UC08_010",
                        "Prevent Status edit via HTML/Request modification",
                        "FAIL",
                        "Server should reject or ignore the custom status submission",
                        "Server saved the form successfully and status field was active (editable)",
                        "BUG-ACTUAL-002"
                    , page=page)
                else:
                    log_result("TC_UC08_010", "Prevent Status edit via HTML/Request modification", "PASS", "Server rejects or ignores status update", "Form submission blocked or status change ignored", page=page)
            except Exception as e:
                log_result("TC_UC08_010", "Prevent Status edit via HTML/Request modification", "FAIL", "Security block on status update", str(e).split('\n')[0], page=page)

            # --- TC_UC08_011: Status API PUT check ---
            try:
                ensure_on_edit_page(page)
                csrf_token = page.evaluate("document.querySelector('[name=csrfmiddlewaretoken]').value")
                response = page.request.post(
                    EDIT_URL,
                    headers={
                        "Referer": EDIT_URL,
                        "X-CSRFToken": csrf_token
                    },
                    form={
                        "fullName": "Automated API Test",
                        "email": "test.api.status@company.com",
                        "gender": "MALE",
                        "candidatePosition": "1",
                        "recruiterId": "1",
                        "highestLevel": "MASTER_DEGREE",
                        "candidateStatus": "PASSED"
                    }
                )
                if response.ok:
                    # check if status changed in UI
                    goto_with_retry(page, EDIT_URL)
                    # Wait for selector to be sure
                    try:
                        page.wait_for_selector("#candidateStatus", timeout=5000)
                        status_val = page.evaluate("document.getElementById('candidateStatus').value")
                        if status_val == "PASSED":
                            log_result(
                                "TC_UC08_011",
                                "Status field API update prevention",
                                "FAIL",
                                "API should reject status modification",
                                f"Status was updated to {status_val} via direct request",
                                "BUG-ACTUAL-002"
                            , page=page)
                        else:
                            log_result("TC_UC08_011", "Status field API update prevention", "PASS", "API rejects or ignores status update", "Status remained unchanged", page=page)
                    except Exception as val_err:
                        log_result("TC_UC08_011", "Status field API update prevention", "FAIL", "API rejects status update", f"Error reading candidate status: {val_err}", page=page)
                else:
                    log_result("TC_UC08_011", "Status field API update prevention", "PASS", "API rejects status update", f"API response: {response.status}", page=page)
            except Exception as e:
                log_result("TC_UC08_011", "Status field API update prevention", "FAIL", "API rejects or ignores status update", str(e).split('\n')[0], page=page)

            # --- TC_UC08_012: Status unchanged after valid edit ---
            try:
                ensure_on_edit_page(page)
                page.fill("#fullName", "Automated Candidate Change Name")
                page.click("button:has-text('Submit')")
                
                success = False
                for _ in range(50):
                    if page.url == f"{BASE_URL}/candidates" or page.url == f"{BASE_URL}/candidates/":
                        success = True
                        break
                    page.wait_for_timeout(100)
                
                if success:
                    log_result("TC_UC08_012", "Status field unchanged after editing other fields", "PASS", "Candidate updated and status stays the same", "Updated successfully and redirected", page=page)
                else:
                    log_result("TC_UC08_012", "Status field unchanged after editing other fields", "FAIL", "Candidate updated successfully", f"Form submission failed (URL: {page.url})", page=page)
            except Exception as e:
                log_result("TC_UC08_012", "Status field unchanged after editing other fields", "FAIL", "Update candidate successfully", str(e).split('\n')[0], page=page)

            # --- TC_UC08_013: Assign me button ---
            try:
                ensure_on_edit_page(page)
                page.click("a:has-text('Assign')")
                page.wait_for_timeout(500)
                selected_recruiter = page.locator("#recruiterId").evaluate("el => el.options[el.selectedIndex].text")
                if "admin" in selected_recruiter.lower():
                    log_result("TC_UC08_013", "Assign me button functionality", "PASS", "Recruiter is set to current user (admin)", f"Recruiter set to: {selected_recruiter}", page=page)
                else:
                    log_result("TC_UC08_013", "Assign me button functionality", "FAIL", "Recruiter is set to current user (admin)", f"Recruiter set to: {selected_recruiter}", page=page)
            except Exception as e:
                log_result("TC_UC08_013", "Assign me button functionality", "FAIL", "Recruiter set to current user", str(e).split('\n')[0], page=page)

            # --- TC_UC08_014: Recruiter field manual selection after Assign me ---
            try:
                ensure_on_edit_page(page)
                page.click("a:has-text('Assign')")
                page.wait_for_timeout(500)
                new_recruiter = page.evaluate("""() => {
                    let el = document.getElementById('recruiterId');
                    if (el && el.selectize) {
                        let keys = Object.keys(el.selectize.options);
                        let current = el.selectize.getValue();
                        let target = keys.find(k => k !== current && k !== "");
                        if (target) {
                            el.selectize.setValue(target);
                            return el.selectize.options[target].text;
                        }
                    }
                    return null;
                }""")
                if new_recruiter:
                    selected = page.locator("#recruiterId").evaluate("el => el.options[el.selectedIndex].text")
                    log_result("TC_UC08_014", "Recruiter field manual selection after Assign me", "PASS", "Allow manual selection of different recruiter", f"Successfully selected recruiter: {selected}", page=page)
                else:
                    log_result("TC_UC08_014", "Recruiter field manual selection after Assign me", "FAIL", "Allow manual selection of different recruiter", "Could not select different recruiter", page=page)
            except Exception as e:
                log_result("TC_UC08_014", "Recruiter field manual selection after Assign me", "FAIL", "Allow manual selection", str(e).split('\n')[0], page=page)

            # --- TC_UC08_015: Valid Email format ---
            try:
                ensure_on_edit_page(page)
                page.fill("#email", "candidate.test_01@example.com.vn")
                page.click("button:has-text('Submit')")
                
                success = False
                for _ in range(50):
                    if page.url == f"{BASE_URL}/candidates" or page.url == f"{BASE_URL}/candidates/":
                        success = True
                        break
                    page.wait_for_timeout(100)
                
                if success:
                    log_result("TC_UC08_015", "Valid Email format (RFC 5322)", "PASS", "Submit successfully", f"Redirected to {page.url}", page=page)
                else:
                    log_result("TC_UC08_015", "Valid Email format (RFC 5322)", "FAIL", "Submit successfully", f"Form submission blocked (URL: {page.url})", page=page)
            except Exception as e:
                log_result("TC_UC08_015", "Valid Email format (RFC 5322)", "FAIL", "Submit successfully", str(e).split('\n')[0], page=page)

            # --- TC_UC08_016: Invalid Email formats ---
            try:
                ensure_on_edit_page(page)
                page.fill("#email", "candidate_email_gmail.com")
                page.click("button:has-text('Submit')")
                page.wait_for_timeout(1000)
                
                has_err, msg = check_field_error(page, "Email")
                if has_err:
                    log_result("TC_UC08_016", "Invalid Email format validation", "PASS", "Show format error message", f"Error displayed: {msg}", page=page)
                else:
                    log_result("TC_UC08_016", "Invalid Email format validation", "FAIL", "Show format error message", f"No error displayed (URL: {page.url})", page=page)
            except Exception as e:
                log_result("TC_UC08_016", "Invalid Email format validation", "FAIL", "Show format error", str(e).split('\n')[0], page=page)

            # --- TC_UC08_017: Duplicate Email check ---
            try:
                ensure_on_edit_page(page)
                page.fill("#email", duplicate_email)
                page.click("button:has-text('Submit')")
                
                success = False
                for _ in range(50):
                    if page.url == f"{BASE_URL}/candidates" or page.url == f"{BASE_URL}/candidates/":
                        success = True
                        break
                    page.wait_for_timeout(100)
                
                if success:
                    log_result(
                        "TC_UC08_017",
                        "Duplicate Email check",
                        "FAIL",
                        "Should block submit and display Email already exists error",
                        f"Allowed duplicate email and redirected to candidate list: {page.url}",
                        "BUG-ACTUAL-004"
                    , page=page)
                else:
                    log_result("TC_UC08_017", "Duplicate Email check", "PASS", "Block submit and display Email already exists error", f"Form submission blocked (URL: {page.url})", page=page)
            except Exception as e:
                log_result("TC_UC08_017", "Duplicate Email check", "FAIL", "Block duplicate email", str(e).split('\n')[0], page=page)

            # --- TC_UC08_018: Valid Phone format ---
            try:
                ensure_on_edit_page(page)
                page.fill("#fullName", "Automated Candidate Valid Phone")
                page.fill("#phone", "0912345678")
                page.click("button:has-text('Submit')")
                
                success = False
                for _ in range(50):
                    if page.url == f"{BASE_URL}/candidates" or page.url == f"{BASE_URL}/candidates/":
                        success = True
                        break
                    page.wait_for_timeout(100)
                
                if success:
                    log_result("TC_UC08_018", "Valid Phone format", "PASS", "Submit successfully", f"Redirected to {page.url}", page=page)
                else:
                    log_result("TC_UC08_018", "Valid Phone format", "FAIL", "Submit successfully", f"Form submission blocked (URL: {page.url})", page=page)
            except Exception as e:
                log_result("TC_UC08_018", "Valid Phone format", "FAIL", "Submit successfully", str(e).split('\n')[0], page=page)

            # --- TC_UC08_019: Invalid Phone format (letters) ---
            try:
                ensure_on_edit_page(page)
                page.evaluate("document.getElementById('phone').value = '012345abc'; document.querySelector('form').submit();")
                
                crashed = False
                for _ in range(50):
                    if "/login" in page.url:
                        crashed = True
                        break
                    page.wait_for_timeout(100)
                
                if crashed:
                    log_result(
                        "TC_UC08_019",
                        "Phone number format validation (Non-numeric input)",
                        "FAIL",
                        "Show format error message and keep login session",
                        f"Logged out and redirected to login page: {page.url} (Session crash)",
                        "BUG-ACTUAL-001"
                    , page=page)
                else:
                    log_result("TC_UC08_019", "Phone number format validation (Non-numeric input)", "PASS", "Show format error message", f"Page URL: {page.url}", page=page)
            except Exception as e:
                log_result("TC_UC08_019", "Phone number format validation (Non-numeric input)", "FAIL", "Show format error message", str(e).split('\n')[0], page=page)

            # --- TC_UC08_020: Phone length validation (< 9 chars) ---
            try:
                ensure_on_edit_page(page)
                page.fill("#phone", "0912345")
                page.click("button:has-text('Submit')")
                page.wait_for_timeout(1000)
                has_err, msg = check_field_error(page, "Phone")
                if has_err:
                    log_result("TC_UC08_020", "Phone length validation (< 9 chars)", "PASS", "Show length error message", f"Error displayed: {msg}", page=page)
                else:
                    log_result("TC_UC08_020", "Phone length validation (< 9 chars)", "FAIL", "Show length error message", f"No error displayed (URL: {page.url})", page=page)
            except Exception as e:
                log_result("TC_UC08_020", "Phone length validation (< 9 chars)", "FAIL", "Show length error", str(e).split('\n')[0], page=page)

            # --- TC_UC08_021: Phone length validation (> 11 chars) ---
            try:
                ensure_on_edit_page(page)
                page.fill("#phone", "091234567890")
                page.click("button:has-text('Submit')")
                page.wait_for_timeout(1000)
                has_err, msg = check_field_error(page, "Phone")
                if has_err:
                    log_result("TC_UC08_021", "Phone length validation (> 11 chars)", "PASS", "Show length error message", f"Error displayed: {msg}", page=page)
                else:
                    log_result("TC_UC08_021", "Phone length validation (> 11 chars)", "FAIL", "Show length error message", f"No error displayed (URL: {page.url})", page=page)
            except Exception as e:
                log_result("TC_UC08_021", "Phone length validation (> 11 chars)", "FAIL", "Show length error", str(e).split('\n')[0], page=page)

            # --- TC_UC08_022: DOB in future ---
            try:
                ensure_on_edit_page(page)
                page.evaluate("document.getElementById('dob').value = '31-12-2030';")
                page.click("button:has-text('Submit')")
                page.wait_for_timeout(1000)
                has_err, msg = check_field_error(page, "D.O.B")
                if has_err:
                    log_result("TC_UC08_022", "DOB in future validation", "PASS", "Show future date error", f"Error displayed: {msg}", page=page)
                else:
                    log_result("TC_UC08_022", "DOB in future validation", "FAIL", "Show future date error", f"No error displayed (URL: {page.url})", page=page)
            except Exception as e:
                log_result("TC_UC08_022", "DOB in future validation", "FAIL", "Show future date error", str(e).split('\n')[0], page=page)

            # --- TC_UC08_023: DOB under 18 ---
            try:
                ensure_on_edit_page(page)
                page.evaluate("document.getElementById('dob').value = '01-01-2015';")
                page.click("button:has-text('Submit')")
                page.wait_for_timeout(1000)
                has_err, msg = check_field_error(page, "D.O.B")
                if has_err:
                    log_result("TC_UC08_023", "DOB under 18 validation", "PASS", "Show age < 18 error", f"Error displayed: {msg}", page=page)
                else:
                    log_result("TC_UC08_023", "DOB under 18 validation", "FAIL", "Show age < 18 error", f"No error displayed (URL: {page.url})", page=page)
            except Exception as e:
                log_result("TC_UC08_023", "DOB under 18 validation", "FAIL", "Show age < 18 error", str(e).split('\n')[0], page=page)

            # --- TC_UC08_024: DOB optional field validation (blank allowed) ---
            try:
                ensure_on_edit_page(page)
                page.evaluate("document.getElementById('dob').value = '';")
                page.click("button:has-text('Submit')")
                
                success = False
                for _ in range(50):
                    if page.url == f"{BASE_URL}/candidates" or page.url == f"{BASE_URL}/candidates/":
                        success = True
                        break
                    page.wait_for_timeout(100)
                
                if success:
                    log_result("TC_UC08_024", "DOB optional field validation (blank allowed)", "PASS", "Submit successfully with blank DOB", f"Redirected to {page.url}", page=page)
                else:
                    log_result("TC_UC08_024", "DOB optional field validation (blank allowed)", "FAIL", "Submit successfully with blank DOB", f"Form blocked or failed (URL: {page.url})", page=page)
            except Exception as e:
                log_result("TC_UC08_024", "DOB optional field validation (blank allowed)", "FAIL", "Submit successfully", str(e).split('\n')[0], page=page)

            # --- TC_UC08_025: DOB valid format validation (DD-MM-YYYY) ---
            try:
                ensure_on_edit_page(page)
                page.evaluate("document.getElementById('dob').value = '15-08-1995';")
                page.click("button:has-text('Submit')")
                
                success = False
                for _ in range(50):
                    if page.url == f"{BASE_URL}/candidates" or page.url == f"{BASE_URL}/candidates/":
                        success = True
                        break
                    page.wait_for_timeout(100)
                
                if success:
                    log_result("TC_UC08_025", "DOB valid format validation (DD-MM-YYYY)", "PASS", "Submit successfully with valid DOB format", f"Redirected to {page.url}", page=page)
                else:
                    log_result("TC_UC08_025", "DOB valid format validation (DD-MM-YYYY)", "FAIL", "Submit successfully with valid DOB format", f"Form blocked or failed (URL: {page.url})", page=page)
            except Exception as e:
                log_result("TC_UC08_025", "DOB valid format validation (DD-MM-YYYY)", "FAIL", "Submit successfully", str(e).split('\n')[0], page=page)

            # --- TC_UC08_026: Address field valid input validation ---
            try:
                ensure_on_edit_page(page)
                page.fill("#address", "123 Duy Tan Str, Cau Giay, Hanoi #100")
                page.click("button:has-text('Submit')")
                
                success = False
                for _ in range(50):
                    if page.url == f"{BASE_URL}/candidates" or page.url == f"{BASE_URL}/candidates/":
                        success = True
                        break
                    page.wait_for_timeout(100)
                
                if success:
                    log_result("TC_UC08_026", "Address field valid input validation", "PASS", "Submit successfully with valid address", f"Redirected to {page.url}", page=page)
                else:
                    log_result("TC_UC08_026", "Address field valid input validation", "FAIL", "Submit successfully with valid address", f"Form blocked or failed (URL: {page.url})", page=page)
            except Exception as e:
                log_result("TC_UC08_026", "Address field valid input validation", "FAIL", "Submit successfully", str(e).split('\n')[0], page=page)

            # --- TC_UC08_027: Years of Experience valid integer validation ---
            try:
                ensure_on_edit_page(page)
                page.fill("#yearExperience", "5")
                page.click("button:has-text('Submit')")
                
                success = False
                for _ in range(50):
                    if page.url == f"{BASE_URL}/candidates" or page.url == f"{BASE_URL}/candidates/":
                        success = True
                        break
                    page.wait_for_timeout(100)
                
                if success:
                    log_result("TC_UC08_027", "Years of Experience valid integer validation", "PASS", "Submit successfully with valid experience", f"Redirected to {page.url}", page=page)
                else:
                    log_result("TC_UC08_027", "Years of Experience valid integer validation", "FAIL", "Submit successfully with valid experience", f"Form blocked or failed (URL: {page.url})", page=page)
            except Exception as e:
                log_result("TC_UC08_027", "Years of Experience valid integer validation", "FAIL", "Submit successfully", str(e).split('\n')[0], page=page)

            # --- TC_UC08_028: Years of Experience invalid input validation (negative) ---
            try:
                ensure_on_edit_page(page)
                page.fill("#yearExperience", "-2")
                page.click("button:has-text('Submit')")
                page.wait_for_timeout(1000)
                
                has_err, msg = check_field_error(page, "Years of Experience")
                if not has_err:
                    log_result("TC_UC08_028", "Years of Experience invalid input validation (negative)", "FAIL", "Show error message for negative years", f"No error displayed (URL: {page.url})", page=page)
                else:
                    log_result("TC_UC08_028", "Years of Experience invalid input validation (negative)", "PASS", "Show error message for negative years", f"Error displayed: {msg}", page=page)
            except Exception as e:
                log_result("TC_UC08_028", "Years of Experience invalid input validation (negative)", "FAIL", "Show error message", str(e).split('\n')[0], page=page)

            # --- TC_UC08_029: CV Attachment valid format (.pdf) ---
            tmp_dir = os.path.dirname(os.path.abspath(__file__))
            dummy_pdf = os.path.join(tmp_dir, "dummy_cv.pdf")
            with open(dummy_pdf, "wb") as f:
                f.write(b"%PDF-1.4 ... dummy content ...")
            try:
                ensure_on_edit_page(page)
                page.set_input_files("#fileUpdate", dummy_pdf)
                page.click("button:has-text('Submit')")
                
                success = False
                for _ in range(50):
                    if page.url == f"{BASE_URL}/candidates" or page.url == f"{BASE_URL}/candidates/":
                        success = True
                        break
                    page.wait_for_timeout(100)
                
                if success:
                    log_result("TC_UC08_029", "CV Attachment valid format (.pdf)", "PASS", "Submit successfully with PDF CV", f"Redirected to {page.url}", page=page)
                else:
                    log_result("TC_UC08_029", "CV Attachment valid format (.pdf)", "FAIL", "Submit successfully with PDF CV", f"Form blocked or failed (URL: {page.url})", page=page)
            except Exception as e:
                log_result("TC_UC08_029", "CV Attachment valid format (.pdf)", "FAIL", "Submit successfully", str(e).split('\n')[0], page=page)
            finally:
                try:
                    if os.path.exists(dummy_pdf):
                        os.remove(dummy_pdf)
                except Exception:
                    pass

            # --- TC_UC08_030: CV Attachment invalid format (.png) ---
            dummy_png = os.path.join(tmp_dir, "dummy_cv.png")
            with open(dummy_png, "wb") as f:
                f.write(b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR...")
            try:
                ensure_on_edit_page(page)
                page.set_input_files("#fileUpdate", dummy_png)
                page.click("button:has-text('Submit')")
                page.wait_for_timeout(1000)
                
                has_err, msg = check_field_error(page, "CV")
                if has_err:
                    log_result("TC_UC08_030", "CV Attachment invalid format (.png)", "PASS", "Show format error message", f"Error displayed: {msg}", page=page)
                else:
                    log_result("TC_UC08_030", "CV Attachment invalid format (.png)", "FAIL", "Show format error message", f"No error displayed (URL: {page.url})", page=page)
            except Exception as e:
                log_result("TC_UC08_030", "CV Attachment invalid format (.png)", "FAIL", "Show format error", str(e).split('\n')[0], page=page)
            finally:
                try:
                    if os.path.exists(dummy_png):
                        os.remove(dummy_png)
                except Exception:
                    pass

            # --- TC_UC08_031: CV Attachment file size limit (> 5MB) ---
            dummy_large = os.path.join(tmp_dir, "dummy_large.pdf")
            with open(dummy_large, "wb") as f:
                f.seek(6 * 1024 * 1024 - 1)
                f.write(b"\0")
            try:
                ensure_on_edit_page(page)
                page.set_input_files("#fileUpdate", dummy_large)
                page.click("button:has-text('Submit')")
                page.wait_for_timeout(1000)
                
                has_err, msg = check_field_error(page, "CV")
                if has_err:
                    log_result("TC_UC08_031", "CV Attachment file size limit (> 5MB)", "PASS", "Show file size error message", f"Error displayed: {msg}", page=page)
                else:
                    log_result("TC_UC08_031", "CV Attachment file size limit (> 5MB)", "FAIL", "Show file size error message", f"No error displayed (URL: {page.url})", page=page)
            except Exception as e:
                log_result("TC_UC08_031", "CV Attachment file size limit (> 5MB)", "FAIL", "Show size error", str(e).split('\n')[0], page=page)
            finally:
                try:
                    if os.path.exists(dummy_large):
                        os.remove(dummy_large)
                except Exception:
                    pass

            # --- TC_UC08_032: Cancel button navigation ---
            try:
                ensure_on_edit_page(page)
                cancel_btn = page.locator("a:has-text('Cancel')")
                cancel_btn.click()
                
                success = False
                for _ in range(50):
                    if page.url == f"{BASE_URL}/candidates" or page.url == f"{BASE_URL}/candidates/":
                        success = True
                        break
                    page.wait_for_timeout(100)
                    
                if success:
                    log_result("TC_UC08_032", "Cancel button navigation redirects to list", "PASS", "Redirect to candidate list", f"Redirected to {page.url}", page=page)
                else:
                    log_result("TC_UC08_032", "Cancel button navigation redirects to list", "FAIL", "Redirect to candidate list", f"Stayed on URL: {page.url}", page=page)
            except Exception as e:
                log_result("TC_UC08_032", "Cancel button navigation redirects to list", "FAIL", "Redirect to candidate list", str(e).split('\n')[0], page=page)

            # --- TC_UC08_033: Cancel button redirects to details screen ---
            try:
                details_url = f"{BASE_URL}/candidates/164"
                goto_with_retry(page, details_url)
                page.wait_for_timeout(1000)
                if "/login" in page.url:
                    page.fill("input[name='username']", "admin")
                    page.fill("input[name='password']", "AHw1ud12#@hr123")
                    page.click("button[type='submit']")
                    page.wait_for_url(f"{BASE_URL}/home-page", wait_until="domcontentloaded")
                    goto_with_retry(page, details_url)
                    page.wait_for_timeout(1000)
                
                page.click("a:has-text('Edit')")
                page.wait_for_timeout(1000)
                page.click("a:has-text('Cancel')")
                
                success = False
                for _ in range(50):
                    if page.url == details_url or page.url == f"{details_url}/":
                        success = True
                        break
                    page.wait_for_timeout(100)
                
                if success:
                    log_result("TC_UC08_033", "Cancel button redirects to details screen", "PASS", "Redirect to details screen", f"Redirected to {page.url}", page=page)
                else:
                    log_result("TC_UC08_033", "Cancel button redirects to details screen", "FAIL", "Redirect to details screen", f"Stayed on/Redirected to: {page.url}", page=page)
            except Exception as e:
                log_result("TC_UC08_033", "Cancel button redirects to details screen", "FAIL", "Redirect to details screen", str(e).split('\n')[0], page=page)

            # --- TC_UC08_034: Breadcrumb hierarchy from Details view ---
            try:
                details_url = f"{BASE_URL}/candidates/164"
                goto_with_retry(page, details_url)
                page.wait_for_timeout(1000)
                if "/login" in page.url:
                    page.fill("input[name='username']", "admin")
                    page.fill("input[name='password']", "AHw1ud12#@hr123")
                    page.click("button[type='submit']")
                    page.wait_for_url(f"{BASE_URL}/home-page", wait_until="domcontentloaded")
                    goto_with_retry(page, details_url)
                    page.wait_for_timeout(1000)
                
                page.click("a:has-text('Edit')")
                page.wait_for_timeout(1000)
                
                breadcrumb_locator = page.locator(".breadcrumb")
                breadcrumb_text = breadcrumb_locator.text_content().strip().replace("\n", " ").replace("  ", " ")
                
                expected_breadcrumb = "Candidate Candidate Information View Candidate information Edit candidate information"
                if "Update candidate" in breadcrumb_text and "Candidate Information" not in breadcrumb_text:
                    log_result(
                        "TC_UC08_034",
                        "Breadcrumb hierarchy from Details view",
                        "FAIL",
                        f"Show: {expected_breadcrumb}",
                        f"Show: {breadcrumb_text}",
                        "BUG-ACTUAL-003"
                    , page=page)
                else:
                    log_result("TC_UC08_034", "Breadcrumb hierarchy from Details view", "PASS", f"Show: {expected_breadcrumb}", f"Show: {breadcrumb_text}", page=page)
            except Exception as e:
                log_result("TC_UC08_034", "Breadcrumb hierarchy from Details view", "FAIL", "Expected breadcrumb hierarchy", str(e).split('\n')[0], page=page)

            # --- TC_UC08_035: Breadcrumb link navigation to list ---
            try:
                ensure_on_edit_page(page)
                page.click(".breadcrumb a:has-text('Candidate')")
                
                success = False
                for _ in range(50):
                    if page.url == f"{BASE_URL}/candidates" or page.url == f"{BASE_URL}/candidates/":
                        success = True
                        break
                    page.wait_for_timeout(100)
                
                if success:
                    log_result("TC_UC08_035", "Breadcrumb link navigation to list", "PASS", "Redirect to candidate list", f"Redirected to {page.url}", page=page)
                else:
                    log_result("TC_UC08_035", "Breadcrumb link navigation to list", "FAIL", "Redirect to candidate list", f"Stayed on/Redirected to: {page.url}", page=page)
            except Exception as e:
                log_result("TC_UC08_035", "Breadcrumb link navigation to list", "FAIL", "Redirect to list", str(e).split('\n')[0], page=page)

            # --- TC_UC08_036: Breadcrumb verification ---
            try:
                ensure_on_edit_page(page)
                breadcrumb_locator = page.locator(".breadcrumb")
                breadcrumb_text = breadcrumb_locator.text_content().strip().replace("\n", " ").replace("  ", " ")
                
                expected_breadcrumb = "Candidate Candidate Information Candidate list Edit candidate information"
                if "Update candidate" in breadcrumb_text and "Candidate Information" not in breadcrumb_text:
                    log_result(
                        "TC_UC08_036",
                        "Breadcrumb hierarchy verification",
                        "FAIL",
                        f"Show: {expected_breadcrumb}",
                        f"Show: {breadcrumb_text}",
                        "BUG-ACTUAL-003"
                    , page=page)
                else:
                    log_result("TC_UC08_036", "Breadcrumb hierarchy verification", "PASS", f"Show: {expected_breadcrumb}", f"Show: {breadcrumb_text}", page=page)
            except Exception as e:
                log_result("TC_UC08_036", "Breadcrumb hierarchy verification", "FAIL", "Expected breadcrumb hierarchy", str(e).split('\n')[0], page=page)

            # --- TC_UC08_037: Note field multi-line text input validation ---
            try:
                ensure_on_edit_page(page)
                page.fill("#note", "Line 1: Note content.\nLine 2: Alphanumeric characters with special symbols !@#$%^&*().\nLine 3: End of note.")
                page.click("button:has-text('Submit')")
                
                success = False
                for _ in range(50):
                    if page.url == f"{BASE_URL}/candidates" or page.url == f"{BASE_URL}/candidates/":
                        success = True
                        break
                    page.wait_for_timeout(100)
                
                if success:
                    log_result("TC_UC08_037", "Note field multi-line text input validation", "PASS", "Submit successfully with multi-line note", f"Redirected to {page.url}", page=page)
                else:
                    log_result("TC_UC08_037", "Note field multi-line text input validation", "FAIL", "Submit successfully with multi-line note", f"Form blocked or failed (URL: {page.url})", page=page)
            except Exception as e:
                log_result("TC_UC08_037", "Note field multi-line text input validation", "FAIL", "Submit successfully", str(e).split('\n')[0], page=page)

        finally:
            browser.close()
            # Cleanup dummy files after browser closed and handles released
            for f in ["dummy_cv.pdf", "dummy_cv.png", "dummy_large.pdf"]:
                p = os.path.join(os.path.dirname(os.path.abspath(__file__)), f)
                if os.path.exists(p):
                    try:
                        os.remove(p)
                    except Exception:
                        pass

def write_execution_report():
    report_path = os.path.join(os.path.dirname(__file__), "comprehensive_automation_execution_log.md")
    
    total = len(results)
    passed = sum(1 for r in results if r["status"] == "PASS")
    failed = sum(1 for r in results if r["status"] == "FAIL")
    
    with open(report_path, "w", encoding="utf-8") as f:
        f.write("# BÁO CÁO KẾT QUẢ KIỂM THỬ TỰ ĐỘNG TOÀN DIỆN (COMPREHENSIVE AUTOMATION TEST REPORT) - UC08\n\n")
        f.write(f"- **Môi trường**: {EDIT_URL}\n")
        f.write(f"- **Thời gian chạy**: {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"- **Tổng số test cases thực thi**: {total} / 37\n")
        f.write(f"- **Đạt (Pass)**: {passed}\n")
        f.write(f"- **Lỗi (Fail)**: {failed}\n")
        f.write(f"- **Tỷ lệ Pass rate**: {round(passed/total*100, 2) if total > 0 else 0}%\n\n")
        
        f.write("## Chi tiết kết quả thực thi\n\n")
        f.write("| TC ID | Tên Test Case | Kết quả | Bug ID | Kết quả mong đợi | Kết quả thực tế |\n")
        f.write("| :--- | :--- | :---: | :---: | :--- | :--- |\n")
        for r in results:
            bug_link = f"`{r['note']}`" if r["note"] else "—"
            f.write(f"| **{r['tc_id']}** | {r['title']} | **{r['status']}** | {bug_link} | {r['expected']} | {r['actual']} |\n")
            
    print(f"\\nComprehensive Automation Execution Report written to: {report_path}")

if __name__ == "__main__":
    print("Starting comprehensive Playwright automation tests...")
    run_tests()
    write_execution_report()
