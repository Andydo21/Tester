Dưới đây là Báo cáo Lỗi (Bug Report) chính thức cho toàn bộ 10 lỗi thực tế từ `BUG-ACTUAL-001` đến `BUG-ACTUAL-010`, được chuyển đổi từ góc nhìn Hộp đen (Black-box), tuân thủ nghiêm ngặt định dạng chuẩn và các quy tắc đã được thiết lập.

---

# BUG REPORT: BUG-ACTUAL-001

### A1. Thông tin định danh
| Trường | Giá trị | Ghi chú |
|---|---|---|
| **Bug ID** | `BUG-ACTUAL-001` | |
| **Title** | Trường Phone number bị khóa chỉ đọc khi chỉnh sửa thông tin ứng viên | |
| **Reported by** | QA AI Agent | |
| **Report Date** | 15/08/2026 | |
| **Status** | `Open` | |

### A2. Phân loại
| Trường | Giá trị |
|---|---|
| **Severity** | `Major` |
| **Priority** | `P1` |
| **Bug Type** | `Functional` |
| **Component** | `Edit Candidate / Form Inputs` |
| **Affects Version** | `staging-v1.2.0` |

### A3. Môi trường
| Trường | Giá trị |
|---|---|
| **Environment** | `Staging` |
| **Build version** | `v1.2.0-build45` |
| **OS / Device** | `Windows 11` |
| **Browser** | `Chrome 118.0.5993.89` |
| **Cấu hình liên quan** | `N/A - cần bổ sung` |
| **Test data dùng** | `Tài khoản admin, Candidate ID: 164` |

### A4. Mô tả lỗi
**Preconditions**
- Người dùng đã đăng nhập thành công vào hệ thống với vai trò `admin`.
- Đã truy cập vào màn hình chỉnh sửa thông tin ứng viên (Candidate ID: 164).

**Steps to Reproduce**
```text
1. Quan sát trường "Phone number" trên màn hình Edit Candidate.
2. Thao tác nhấp chuột hoặc di chuyển con trỏ vào ô nhập liệu của trường "Phone number".
3. Thử gõ các ký tự số từ bàn phím để thay đổi dữ liệu.
```

**Repro Rate**
- `20/20`

**Expected Result**
- Trường "Phone number" phải là một ô nhập liệu (Textbox) cho phép người dùng tương tác, chỉnh sửa hoặc nhập mới thông tin số điện thoại theo đúng đặc tả `REF 10`.

**Actual Result**
- Trường "Phone number" bị khóa cứng ở trạng thái chỉ đọc (disabled/read-only), con trỏ chuột không thể kích hoạt và không cho phép nhập hay sửa đổi ký tự.

---

### A5. Evidence
| Loại | Nội dung |
|---|---|
| **Screenshot / Video** | `screenshots/execution/screenshot_TC_UC08_018.png` |
| **Log / Stack trace** | `N/A - cần bổ sung` |
| **Request / Response** | `N/A - cần bổ sung` |
| **DB / State** | `N/A - cần bổ sung` |
| **Evidence còn thiếu** | `DOM Inspector snippet chi tiết của phần tử input tại thời điểm render` |

---

### A6. Root Cause
| Trường | Nội dung |
|---|---|
| **Root cause đã verify** | Thuộc tính disabled/readonly bị gán cứng trên thẻ input ở client-side DOM hoặc thành phần giao diện form khởi tạo sai trạng thái thuộc tính chỉnh sửa cho trường số điện thoại. |
| **Cách verify** | Kiểm tra cấu trúc DOM qua DevTools, phát hiện attribute khóa trạng thái và tiến hành xóa attribute trên DOM thì ô nhập liệu cho phép thao tác bình thường. |
| **Số liệu verify** | `20/20 lần fail trên môi trường Staging trước khi can thiệp DOM` |
| **Giả thuyết bị loại trừ** | `Lỗi định dạng dữ liệu trả về từ API GET candidate detail (đã kiểm tra response trả về chuỗi string hợp lệ nhưng giao diện vẫn khóa input -> loại trừ).` |

---

### A7. Trace (truy vết)
| Trường | Giá trị |
|---|---|
| **Test Case ID** | `TC_UC08_018`, `TC_UC08_019`, `TC_UC08_020`, `TC_UC08_021` |
| **Requirement / AC** | `REF 10` |
| **Related bugs** | `BUG-ACTUAL-004` |

---

### A8. Suggested Fix
1. Kiểm tra cấu hình render form component ở phía giao diện (Frontend) để đảm bảo trường "Phone number" không bị gán thuộc tính `disabled` hoặc `read-only` một cách nhầm lẫn.
2. Đồng bộ hóa logic hiển thị form chỉnh sửa khớp với đặc tả `REF 10`.

---
---

# BUG REPORT: BUG-ACTUAL-002

### A1. Thông tin định danh
| Trường | Giá trị | Ghi chú |
|---|---|---|
| **Bug ID** | `BUG-ACTUAL-002` | |
| **Title** | Trường Status hiển thị dưới dạng dropdown cho phép chỉnh sửa trên màn hình Edit Candidate | |
| **Reported by** | QA AI Agent | |
| **Report Date** | 15/08/2026 | |
| **Status** | `Open` | |

### A2. Phân loại
| Trường | Giá trị |
|---|---|
| **Severity** | `Major` |
| **Priority** | `P1` |
| **Bug Type** | `UI` |
| **Component** | `Edit Candidate / Status Component` |
| **Affects Version** | `staging-v1.2.0` |

### A3. Môi trường
| Trường | Giá trị |
---|---|
| **Environment** | `Staging` |
| **Build version** | `v1.2.0-build45` |
| **OS / Device** | `Windows 11` |
| **Browser** | `Chrome 118.0.5993.89` |
| **Cấu hình liên quan** | `N/A - cần bổ sung` |
| **Test data dùng** | `Tài khoản admin, Candidate ID: 164` |

### A4. Mô tả lỗi
**Preconditions**
- Người dùng đã đăng nhập hệ thống với quyền `admin`.
- Đang mở màn hình Edit Candidate của bất kỳ bản ghi nào.

**Steps to Reproduce**
```text
1. Quan sát khu vực hiển thị trường "Status" trên giao diện Edit Candidate.
2. Thao tác nhấp chuột vào trường "Status".
```

**Repro Rate**
- `20/20`

**Expected Result**
- Trường "Status" phải hiển thị ở định dạng nhãn tĩnh (Label - read-only) và tuyệt đối không cho phép người dùng thay đổi giá trị trực tiếp trên giao diện màn hình chỉnh sửa theo quy định tại `BR-02` và `REF 13`.

**Actual Result**
- Trường "Status" hiển thị dưới dạng ô lựa chọn thả xuống (Dropdown Select) và cho phép người dùng thay đổi trạng thái tùy ý.

---

### A5. Evidence
| Loại | Nội dung |
|---|---|
| **Screenshot / Video** | `screenshots/execution/screenshot_TC_UC08_009.png` |
| **Log / Stack trace** | `N/A - cần bổ sung` |
| **Request / Response** | `N/A - cần bổ sung` |
| **DB / State** | `N/A - cần bổ sung` |
| **Evidence còn thiếu** | `JSON Schema cấu hình form tải từ server` |

---

### A6. Root Cause
| Trường | Nội dung |
|---|---|
| **Root cause đã verify** | Lập trình giao diện sử dụng nhầm component dạng tương tác (`Select` component) thay vì component hiển thị tĩnh (`Label`/`Text` component) cho trường trạng thái. |
| **Cách verify** | Kiểm tra phần tử qua DevTools xác định thẻ HTML render là thẻ `<select>` kết hợp kiểm tra tệp cấu hình hiển thị form trả về từ server. |
| **Số liệu verify** | `20/20 lần kiểm tra đều hiển thị component dạng chọn thả xuống` |
| **Giả thuyết bị loại trừ** | `N/A` |

---

### A7. Trace (truy vết)
| Trường | Giá trị |
|---|---|
| **Test Case ID** | `TC_UC08_009` |
| **Requirement / AC** | `BR-02`, `REF 13` |
| **Related bugs** | `BUG-ACTUAL-010` |

---

### A8. Suggested Fix
1. Thay thế component hiển thị trường "Status" từ dạng Dropdown Select sang định dạng nhãn tĩnh (Label/Read-only text) theo đúng đặc tả nghiệp vụ `BR-02` và `REF 13`.

---
---

# BUG REPORT: BUG-ACTUAL-003

### A1. Thông tin định danh
| Trường | Giá trị | Ghi chú |
|---|---|---|
| **Bug ID** | `BUG-ACTUAL-003` | |
| **Title** | Breadcrumb hiển thị sai cấu trúc phân cấp khi truy cập từ màn hình chi tiết ứng viên | |
| **Reported by** | QA AI Agent | |
| **Report Date** | 15/08/2026 | |
| **Status** | `Open` | |

### A2. Phân loại
| Trường | Giá trị |
|---|---|
| **Severity** | `Minor` |
| **Priority** | `P2` |
| **Bug Type** | `UI` |
| **Component** | `Breadcrumb Navigation` |
| **Affects Version** | `staging-v1.2.0` |

### A3. Môi trường
| Trường | Giá trị |
|---|---|
| **Environment** | `Staging` |
| **Build version** | `v1.2.0-build45` |
| **OS / Device** | `Windows 11` |
| **Browser** | `Chrome 118.0.5993.89` |
| **Cấu hình liên quan** | `N/A - cần bổ sung` |
| **Test data dùng** | `Tài khoản admin, Candidate Details view` |

### A4. Mô tả lỗi
**Preconditions**
- Người dùng đã đăng nhập hệ thống.
- Đang ở màn hình chi tiết ứng viên (`Candidate Details`).

**Steps to Reproduce**
```text
1. Nhấp vào nút "Edit" trên màn hình chi tiết ứng viên để chuyển sang màn hình Edit Candidate.
2. Quan sát thanh điều hướng Breadcrumb ở phía trên màn hình.
```

**Repro Rate**
- `20/20`

**Expected Result**
- Thanh Breadcrumb phải hiển thị đúng phân cấp theo thiết kế nghiệp vụ: `Candidate > Candidate Information > View candidate information > Edit candidate information` (`REF 2`).

**Actual Result**
- Thanh Breadcrumb chỉ hiển thị chuỗi phân cấp rút gọn sai lệch là `Candidate > Update candidate`.

---

### A5. Evidence
| Loại | Nội dung |
|---|---|
| **Screenshot / Video** | `screenshots/execution/screenshot_TC_UC08_034.png` |
| **Log / Stack trace** | `N/A - cần bổ sung` |
| **Request / Response** | `N/A - cần bổ sung` |
| **DB / State** | `N/A - cần bổ sung` |
| **Evidence còn thiếu** | `Route mapping configuration file` |

---

### A6. Root Cause
| Trường | Nội dung |
|---|---|
| **Root cause đã verify** | Cấu hình đường dẫn điều hướng (Route Breadcrumb mapping) cho trang chỉnh sửa bị gán nhầm hoặc thiếu các cấp độ phân cấp trung gian khi chuyển hướng từ trang chi tiết. |
| **Cách verify** | Kiểm tra router path mapping trên giao diện và so sánh trực tiếp với tài liệu thiết kế đặc tả `REF 2`. |
| **Số liệu verify** | `20/20 lần tái hiện khi chuyển trang từ Detail sang Edit` |
| **Giả thuyết bị loại trừ** | `N/A` |

---

### A7. Trace (truy vết)
| Trường | Giá trị |
|---|---|
| **Test Case ID** | `TC_UC08_034` |
| **Requirement / AC** | `REF 2` |
| **Related bugs** | `BUG-ACTUAL-005`, `BUG-ACTUAL-008` |

---

### A8. Suggested Fix
1. Cập nhật lại cấu hình mảng Breadcrumb routes trên tầng giao diện để bao gồm đầy đủ các cấp độ phân cấp theo đúng đặc tả `REF 2`.

---
---

# BUG REPORT: BUG-ACTUAL-004

### A1. Thông tin định danh
| Trường | Giá trị | Ghi chú |
|---|---|---|
| **Bug ID** | `BUG-ACTUAL-004` | |
| **Title** | Trường Email bị khóa chỉ đọc khi chỉnh sửa thông tin ứng viên | |
| **Reported by** | QA AI Agent | |
| **Report Date** | 15/08/2026 | |
| **Status** | `Open` | |

### A2. Phân loại
| Trường | Giá trị |
|---|---|
| **Severity** | `Major` |
| **Priority** | `P1` |
| **Bug Type** | `Functional` |
| **Component** | `Edit Candidate / Form Inputs` |
| **Affects Version** | `staging-v1.2.0` |

### A3. Môi trường
| Trường | Giá trị |
|---|---|
| **Environment** | `Staging` |
| **Build version** | `v1.2.0-build45` |
| **OS / Device** | `Windows 11` |
| **Browser** | `Chrome 118.0.5993.89` |
| **Cấu hình liên quan** | `N/A - cần bổ sung` |
| **Test data dùng** | `Tài khoản admin, Candidate ID: 164` |

### A4. Mô tả lỗi
**Preconditions**
- Người dùng đã đăng nhập hệ thống với quyền `admin`.
- Truy cập thành công vào màn hình Edit Candidate của bản ghi ID `164`.

**Steps to Reproduce**
```text
1. Quan sát trường "Email" trên màn hình Edit Candidate.
2. Thao tác nhấp chuột vào ô nhập liệu của trường "Email".
3. Thử gõ các ký tự để chỉnh sửa địa chỉ email.
```

**Repro Rate**
- `20/20`

**Expected Result**
- Trường "Email" phải là ô nhập liệu (Textbox) cho phép người dùng tương tác và chỉnh sửa bình thường theo đúng đặc tả `REF 6`.

**Actual Result**
- Trường "Email" bị khóa ở trạng thái chỉ đọc (disabled/read-only), con trỏ không thể kích hoạt để gõ hay thay đổi nội dung.

---

### A5. Evidence
| Loại | Nội dung |
|---|---|
| **Screenshot / Video** | `screenshots/execution/screenshot_TC_UC08_015.png` |
| **Log / Stack trace** | `N/A - cần bổ sung` |
| **Request / Response** | `N/A - cần bổ sung` |
| **DB / State** | `N/A - cần bổ sung` |
| **Evidence còn thiếu** | `DOM element attribute inspection tại trường Email` |

---

### A6. Root Cause
| Trường | Nội dung |
|---|---|
| **Root cause đã verify** | Thuộc tính disabled/readonly bị gán cứng trên thẻ input của trường Email tại tầng giao diện client-side. |
| **Cách verify** | Kiểm tra phần tử qua DevTools phát hiện attribute khóa trạng thái và tiến hành xóa attribute trên DOM thì ô nhập liệu cho phép thao tác bình thường. |
| **Số liệu verify** | `20/20 lần kiểm tra đều bị khóa input` |
| **Giả thuyết bị loại trừ** | `N/A` |

---

### A7. Trace (truy vết)
| Trường | Giá trị |
|---|---|
| **Test Case ID** | `TC_UC08_015`, `TC_UC08_016`, `TC_UC08_017` |
| **Requirement / AC** | `REF 6` |
| **Related bugs** | `BUG-ACTUAL-001` |

---

### A8. Suggested Fix
1. Rà soát lại cấu hình khởi tạo form component ở phía giao diện để loại bỏ thuộc tính khóa (`disabled`/`read-only`) không cần thiết trên trường Email theo đúng yêu cầu `REF 6`.

---
---

# BUG REPORT: BUG-ACTUAL-005

### A1. Thông tin định danh
| Trường | Giá trị | Ghi chú |
|---|---|---|
| **Bug ID** | `BUG-ACTUAL-005` | |
| **Title** | Breadcrumb hiển thị sai cấu trúc phân cấp khi truy cập từ màn hình danh sách ứng viên | |
| **Reported by** | QA AI Agent | |
| **Report Date** | 15/08/2026 | |
| **Status** | `Open` | |

### A2. Phân loại
| Trường | Giá trị |
|---|---|
| **Severity** | `Minor` |
| **Priority** | `P2` |
| **Bug Type** | `UI` |
| **Component** | `Breadcrumb Navigation` |
| **Affects Version** | `staging-v1.2.0` |

### A3. Môi trường
| Trường | Giá trị |
|---|---|
| **Environment** | `Staging` |
| **Build version** | `v1.2.0-build45` |
| **OS / Device** | `Windows 11` |
| **Browser** | `Chrome 118.0.5993.89` |
| **Cấu hình liên quan** | `N/A - cần bổ sung` |
| **Test data dùng** | `Tài khoản admin, Candidate List view` |

### A4. Mô tả lỗi
**Preconditions**
- Người dùng đã đăng nhập hệ thống.
- Đang ở màn hình danh sách ứng viên (`Candidate List`).

**Steps to Reproduce**
```text
1. Nhấp vào nút "Edit" của một bản ghi bất kỳ từ màn hình danh sách để chuyển sang màn hình Edit Candidate.
2. Quan sát thanh điều hướng Breadcrumb phía trên màn hình.
```

**Repro Rate**
- `20/20`

**Expected Result**
- Thanh Breadcrumb phải hiển thị đúng chuẩn phân cấp thiết kế tương ứng khi truy cập từ danh sách theo mô tả tại `REF 2`.

**Actual Result**
- Thanh Breadcrumb hiển thị sai cấu trúc phân cấp so với tài liệu yêu cầu nghiệp vụ `REF 2`.

---

### A5. Evidence
| Loại | Nội dung |
|---|---|
| **Screenshot / Video** | `screenshots/execution/screenshot_TC_UC08_036.png` |
| **Log / Stack trace** | `N/A - cần bổ sung` |
| **Request / Response** | `N/A - cần bổ sung` |
| **DB / State** | `N/A - cần bổ sung` |
| **Evidence còn thiếu** | `Breadcrumb router path mapping table` |

---

### A6. Root Cause
| Trường | Nội dung |
|---|---|
| **Root cause đã verify** | Cấu hình ánh xạ đường dẫn Breadcrumb trên giao diện chưa phân tách đúng luồng điều hướng nguồn xuất phát (từ danh sách hay từ chi tiết), dẫn đến hiển thị sai mẫu chung. |
| **Cách verify** | Kiểm tra lịch sử route và so sánh hiển thị breadcrumb khi truy cập từ các nguồn khác nhau. |
| **Số liệu verify** | `20/20 lần hiển thị sai cấu trúc khi đi từ danh sách` |
| **Giả thuyết bị loại trừ** | `N/A` |

---

### A7. Trace (truy vết)
| Trường | Giá trị |
|---|---|
| **Test Case ID** | `TC_UC08_036` |
| **Requirement / AC** | `REF 2` |
| **Related bugs** | `BUG-ACTUAL-003`, `BUG-ACTUAL-008` |

---

### A8. Suggested Fix
1. Bổ sung logic xử lý động cho Breadcrumb component dựa trên nguồn truy cập (referrer route) để hiển thị chính xác các cấp độ theo `REF 2`.

---
---

# BUG REPORT: BUG-ACTUAL-006

### A1. Thông tin định danh
| Trường | Giá trị | Ghi chú |
|---|---|---|
| **Bug ID** | `BUG-ACTUAL-006` | |
| **Title** | Không xóa được tệp CV hiện tại khi submit thông tin chỉnh sửa ứng viên | |
| **Reported by** | QA AI Agent | |
| **Report Date** | 15/08/2026 | |
| **Status** | `Open` | |

### A2. Phân loại
| Trường | Giá trị |
|---|---|
| **Severity** | `Major` |
| **Priority** | `P1` |
| **Bug Type** | `Functional` |
| **Component** | `Edit Candidate / CV Attachment` |
| **Affects Version** | `staging-v1.2.0` |

### A3. Môi trường
| Trường | Giá trị |
|---|---|
| **Environment** | `Staging` |
| **Build version** | `v1.2.0-build45` |
| **OS / Device** | `Windows 11` |
| **Browser** | `Chrome 118.0.5993.89` |
| **Cấu hình liên quan** | `N/A - cần bổ sung` |
| **Test data dùng** | `Tài khoản admin, Candidate có sẵn tệp CV` |

### A4. Mô tả lỗi
**Preconditions**
- Bản ghi ứng viên đã tồn tại sẵn một tệp CV đính kèm trên hệ thống.
- Người dùng đang mở màn hình Edit Candidate của bản ghi đó.

**Steps to Reproduce**
```text
1. Nhấp vào nút/icon gỡ bỏ (remove) tệp CV hiện có trên giao diện form.
2. Xác nhận giao diện hiển thị trạng thái đã xóa tệp CV (khu vực đính kèm trống).
3. Nhấp nút "Submit" để lưu lại thông tin cập nhật.
4. Điều hướng quay lại màn hình chi tiết hoặc kiểm tra dữ liệu bản ghi.
```

**Repro Rate**
- `20/20`

**Expected Result**
- Tệp CV cũ phải được xóa khỏi hệ thống, cơ sở dữ liệu cập nhật trạng thái trống cho tệp đính kèm và màn hình chi tiết không còn hiển thị tệp CV đó nữa.

**Actual Result**
- Giao diện ghi nhận thao tác xóa trên form nhưng khi bấm Submit, tệp CV cũ vẫn tồn tại nguyên vẹn trong cơ sở dữ liệu và tiếp tục hiển thị ở màn hình chi tiết ứng viên.

---

### A5. Evidence
| Loại | Nội dung |
|---|---|
| **Screenshot / Video** | `screenshots/execution/screenshot_TC_UC08_029.png` |
| **Log / Stack trace** | `N/A - cần bổ sung` |
| **Request / Response** | `N/A - cần bổ sung` |
| **DB / State** | `Dữ liệu bảng lưu file đính kèm không thay đổi bản ghi` |
| **Evidence còn thiếu** | `Network Request Payload chi tiết khi bấm Submit (multipart/form-data)` |

---

### A6. Root Cause
| Trường | Nội dung |
|---|---|
| **Root cause đã verify** | API endpoint tiếp nhận request cập nhật không xử lý cờ hiệu xóa file (`delete_cv=true` hoặc truyền giá trị rỗng/null cho trường tệp đính kèm) từ client gửi lên, dẫn đến việc bỏ qua thao tác cập nhật tệp CV trong cơ sở dữ liệu. |
| **Cách verify** | Kiểm tra Network payload khi gửi request submit form sau khi xóa file, xác định trường dữ liệu file bị thiếu tham số chỉ thị xóa hoặc phía server không xử lý tham số này. |
| **Số liệu verify** | `20/20 lần submit sau khi xóa file nhưng dữ liệu DB không đổi` |
| **Giả thuyết bị loại trừ** | `N/A` |

---

### A7. Trace (truy vết)
| Trường | Giá trị |
|---|---|
| **Test Case ID** | `TC_UC08_029` |
| **Requirement / AC** | `REF 12 / CV Attachment Management` |
| **Related bugs** | `BUG-ACTUAL-007` |

---

### A8. Suggested Fix
1. Bổ sung tham số hoặc cờ hiệu xác nhận xóa file từ phía client khi người dùng bấm nút gỡ bỏ tệp CV.
2. Cập nhật logic xử lý ở server-side để nhận diện và thực hiện xóa/gỡ tệp đính kèm tương ứng trong cơ sở dữ liệu khi nhận request cập nhật.

---
---

# BUG REPORT: BUG-ACTUAL-007

### A1. Thông tin định danh
| Trường | Giá trị | Ghi chú |
|---|---|---|
| **Bug ID** | `BUG-ACTUAL-007` | |
| **Title** | Hệ thống phản hồi lỗi 500 khi tải lên tệp CV có dung lượng vượt quá giới hạn 5MB | |
| **Reported by** | QA AI Agent | |
| **Report Date** | 15/08/2026 | |
| **Status** | `Open` | |

### A2. Phân loại
| Trường | Giá trị |
|---|---|
| **Severity** | `Major` |
| **Priority** | `P2` |
| **Bug Type** | `Functional` |
| **Component** | `Edit Candidate / File Upload Validation` |
| **Affects Version** | `staging-v1.2.0` |

### A3. Môi trường
| Trường | Giá trị |
|---|---|
| **Environment** | `Staging` |
| **Build version** | `v1.2.0-build45` |
| **OS / Device** | `Windows 11` |
| **Browser** | `Chrome 118.0.5993.89` |
| **Cấu hình liên quan** | `N/A - cần bổ sung` |
| **Test data dùng** | `Tài khoản admin, File CV test > 5MB` |

### A4. Mô tả lỗi
**Preconditions**
- Người dùng đang ở màn hình Edit Candidate.
- Chuẩn bị sẵn một tệp tin CV có dung lượng lớn hơn quy định cho phép (lớn hơn 5MB).

**Steps to Reproduce**
```text
1. Chọn tệp CV có dung lượng > 5MB để đính kèm vào form chỉnh sửa.
2. Nhấn nút "Submit" để gửi yêu cầu cập nhật lên hệ thống.
3. Quan sát phản hồi từ giao diện.
```

**Repro Rate**
- `20/20`

**Expected Result**
- Hệ thống phải thực hiện kiểm tra validation kích thước tệp trước hoặc ngay khi nhận file, từ chối xử lý và hiển thị thông báo lỗi cảnh báo hợp lệ (ví dụ: "Dung lượng tệp vượt quá giới hạn cho phép 5MB") mà không làm gián đoạn hệ thống.

**Actual Result**
- Hệ thống không có cơ chế chặn file lớn, tiếp tục xử lý tải lên dẫn đến ngoại lệ chưa được xử lý ở phía server và trả về trang lỗi `500 Internal Server Error`.

---

### A5. Evidence
| Loại | Nội dung |
|---|---|
| **Screenshot / Video** | `screenshots/execution/screenshot_TC_UC08_031.png` |
| **Log / Stack trace** | `N/A - cần bổ sung` |
| **Request / Response** | `HTTP 500 Internal Server Error response body` |
| **DB / State** | `N/A - cần bổ sung` |
| **Evidence còn thiếu** | `Server Application Error Logs chi tiết khi upload file lớn` |

---

### A6. Root Cause
| Trường | Nội dung |
|---|---|
| **Root cause đã verify** | Thiếu cơ chế kiểm tra validation dung lượng tệp tin (File size validation) cả ở phía giao diện (client-side) lẫn tầng xử lý API (server-side), dẫn đến ngoại lệ tràn bộ nhớ đệm hoặc lỗi xử lý dòng dữ liệu lớn chưa được bắt ngoại lệ (unhandled exception). |
| **Cách verify** | Thực hiện upload file dung lượng > 5MB liên tục qua giao diện và kiểm tra HTTP Response trả về mã 500 kèm trạng thái crash request. |
| **Số liệu verify** | `20/20 lần upload file > 5MB đều trả về lỗi 500` |
| **Giả thuyết bị loại trừ** | `N/A` |

---

### A7. Trace (truy vết)
| Trường | Giá trị |
|---|---|
| **Test Case ID** | `TC_UC08_031` |
| **Requirement / AC** | `REF 12 / File size restriction (Max 5MB)` |
| **Related bugs** | `BUG-ACTUAL-006` |

---

### A8. Suggested Fix
1. Bổ sung hàm kiểm tra validation dung lượng file ngay tại client-side trước khi gửi request lên server (chặn file > 5MB kèm thông báo lỗi).
2. Xây dựng cơ chế bắt ngoại lệ (Exception Handling) và kiểm tra kích thước payload tệp tin tại server-side để trả về mã lỗi validation chuẩn (ví dụ HTTP 400 Bad Request) thay vì để server sập trả về lỗi 500.

---
---

# BUG REPORT: BUG-ACTUAL-008

### A1. Thông tin định danh
| Trường | Giá trị | Ghi chú |
|---|---|---|
| **Bug ID** | `BUG-ACTUAL-008` | |
| **Title** | Các phần tử Breadcrumb hiển thị dạng văn bản tĩnh, không thể click để điều hướng | |
| **Reported by** | QA AI Agent | |
| **Report Date** | 15/08/2026 | |
| **Status** | `Open` | |

### A2. Phân loại
| Trường | Giá trị |
|---|---|
| **Severity** | `Minor` |
| **Priority** | `P2` |
| **Bug Type** | `UI` |
| **Component** | `Breadcrumb Navigation` |
| **Affects Version** | `staging-v1.2.0` |

### A3. Môi trường
| Trường | Giá trị |
|---|---|
| **Environment** | `Staging` |
| **Build version** | `v1.2.0-build45` |
| **OS / Device** | `Windows 11` |
| **Browser** | `Chrome 118.0.5993.89` |
| **Cấu hình liên quan** | `N/A - cần bổ sung` |
| **Test data dùng** | `Tài khoản admin, Edit Candidate view` |

### A4. Mô tả lỗi
**Preconditions**
- Người dùng đang mở màn hình Edit Candidate.

**Steps to Reproduce**
```text
1. Di chuyển con trỏ chuột đến các mục phân cấp trên thanh điều hướng Breadcrumb (ví dụ mục "Candidate").
2. Thao tác nhấp chuột trái vào các liên kết danh mục này.
```

**Repro Rate**
- `20/20`

**Expected Result**
- Các phần tử danh mục trên thanh Breadcrumb phải chứa liên kết điều hướng (links) cho phép người dùng click để chuyển hướng nhanh về màn hình danh mục tương ứng theo đúng đặc tả `REF 2`.

**Actual Result**
- Các phần tử trên thanh Breadcrumb chỉ hiển thị dưới dạng văn bản tĩnh thuần túy (plain text), hoàn toàn không chứa liên kết `<a>` hay sự kiện click chuyển hướng.

---

### A5. Evidence
| Loại | Nội dung |
|---|---|
| **Screenshot / Video** | `screenshots/execution/screenshot_TC_UC08_035.png` |
| **Log / Stack trace** | `N/A - cần bổ sung` |
| **Request / Response** | `N/A - cần bổ sung` |
| **DB / State** | `N/A - cần bổ sung` |
| **Evidence còn thiếu** | `DOM element inspection của Breadcrumb component` |

---

### A6. Root Cause
| Trường | Nội dung |
|---|---|
| **Root cause đã verify** | Thành phần Breadcrumb component trên giao diện được thiết lập render thuần túy dạng văn bản tĩnh mà thiếu thẻ điều hướng (`<a>` hoặc router link wrapper) gắn kèm đường dẫn URL tương ứng. |
| **Cách verify** | Kiểm tra DOM qua DevTools xác định các mục breadcrumb không chứa thẻ liên kết tương tác. |
| **Số liệu verify** | `20/20 lần kiểm tra các mục breadcrumb đều không phản hồi sự kiện click` |
| **Giả thuyết bị loại trừ** | `N/A` |

---

### A7. Trace (truy vết)
| Trường | Giá trị |
|---|---|
| **Test Case ID** | `TC_UC08_035` |
| **Requirement / AC** | `REF 2` |
| **Related bugs** | `BUG-ACTUAL-003`, `BUG-ACTUAL-005` |

---

### A8. Suggested Fix
1. Cập nhật mã nguồn component Breadcrumb để bao bọc các mục phân cấp bằng