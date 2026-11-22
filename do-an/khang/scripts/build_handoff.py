import csv, hashlib, html, json, platform, re, sys
from collections import Counter
from datetime import datetime, timezone, timedelta
from pathlib import Path
from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

BASE=Path(__file__).resolve().parent
REPO=Path(__file__).resolve().parents[3] if BASE.name=='scripts' else BASE/'QA-QC-khang'
ROOT=REPO/'do-an'/'khang'; E=ROOT/'evidence'/'2026-11-22'; OUTPUT=ROOT/'documents'
OUTPUT.mkdir(parents=True,exist_ok=True)
BT=REPO/'bai-tap'/'walkthrough'/'khang'; BT.mkdir(parents=True,exist_ok=True)
raw=json.loads((E/'results.json').read_text(encoding='utf8'))
extra=json.loads((E/'retest-and-web.json').read_text(encoding='utf8'))
effective=[]
for row in raw['results']:
    row=dict(row)
    if row['id']=='KH-085':
        rt=next(x for x in extra if x.get('retests')=='KH-085')
        row.update(result=rt['result'],actual=rt['actual'],retestEvidence='retest-and-web.json#RT-002',initialResult='NETWORK_ERROR')
    effective.append(row)
for row in extra:
    if row['id'].startswith('RT-'):continue
    effective.append(dict(row,group='Web HTTP',role=row['id'].split('-')[-1]))
counts=Counter(x['result'] for x in effective); groups=Counter(x['group'] for x in effective)
f=raw['fixtures']; order=f['createdOrder']; data=f['selectedData']
canonical={'scope':'HTTP/API and Web SSR forms; latest result per check, excludes repeated setup runs',
 'checkedAt':extra[-1]['checkedAtUtc'],'results':effective,'summary':dict(counts),
 'sourceReferenceSha':raw['sourceReferenceSha'],'deployedSha':'UNCONFIRMED',
 'initialMainRun':{'pass':95,'networkError':1,'total':96},'retryResolved':'KH-085 -> RT-002',
 'groups':dict(groups),'confirmedProductDefects':0,'fixtures':f}
(E/'dashboard-data.json').write_text(json.dumps(canonical,ensure_ascii=False,indent=2),encoding='utf8')
fields=['id','group','name','role','expected','actual','result','retestEvidence']
with (E/'effective-results.csv').open('w',encoding='utf-8-sig',newline='') as file:
    w=csv.DictWriter(file,fieldnames=fields,extrasaction='ignore');w.writeheader();w.writerows(effective)

def csvout(path,fields,rows):
    with path.open('w',encoding='utf-8-sig',newline='') as file:
        w=csv.DictWriter(file,fieldnames=fields);w.writeheader();w.writerows(rows)

pending=[
 ('P01','T06','Nhóm trưởng xác nhận phạm vi T01 và phiên bản deploy hiện tại','Thuận và người vận hành','Chờ xác nhận','T01 vẫn todo; SHA nguồn main không chứng thực binary Azure'),
 ('P02','T06','Diễn tập backup và restore trên bản sao riêng','Người quản trị DB','Chưa thực hiện','Không có quyền SQL/Azure và bản sao lưu trong phiên làm việc'),
 ('P03','T06 T13','Kiểm thử UI tương tác và responsive trên trình duyệt','Khang phối hợp Thành','Chưa thực hiện','Browser tích hợp không khả dụng; không suy ra từ SSR HTML'),
 ('P04','T08 T13','Nhận test case T05 và nhật ký T07 chính thức','Thành','Chờ đầu vào','Bộ 108 kiểm tra hỗ trợ không thay sản phẩm hoặc nghiệm thu T07'),
 ('P05','T08','Retest lỗi mới hoặc bản sửa nếu có','Khang phối hợp người sửa','Chưa phát sinh trong lượt này','Chưa có lỗi nghiệp vụ được xác nhận; không lập lỗi giả'),
 ('P06','T11 T18','Đối chiếu đánh giá T09 và chốt ưu tiên nguồn lực','Thuần và nhóm trưởng','Chờ đầu vào','T09 đang todo; chủ trì và effort ở kế hoạch là đề xuất'),
 ('P07','T13','Nhập xuất kho hợp lệ và chặn xuất vượt tồn trên fixture riêng','Thành phối hợp Khang','Chưa thực hiện','Chỉ đọc tồn kho và xác minh bán hàng không trừ kho'),
 ('P08','BT07','Xác nhận lịch nền tảng phiên bản và họp Walkthrough thật','Thuận cùng nhóm','Chưa thực hiện','Lịch dự kiến 08 giờ 17/12/2026; chưa có biên bản hoặc tham dự thực tế'),
 ('P09','BT07','Chốt quyết định người xử lý và hạn cho QS01 đến QS09','Cả nhóm trong phiên','Chờ phiên','Quan sát của Thành chưa phải kết luận tập thể'),
 ('P10','T06 T08 T11 T13 T18 BT07','Gửi báo cáo và chuyển trạng thái trên trang quản lý','Khang sau đăng nhập','Chưa gửi trên trang','API session hiện signedIn false; không có phiên được phép cập nhật'),
]
csvout(ROOT/'outstanding.csv',['id','tasks','work','owner','status','reason'],[dict(zip(['id','tasks','work','owner','status','reason'],x)) for x in pending])
bugfields=['id','kind','title','severity','priority','status','testCase','steps','expected','actual','evidence','rootCause','retest','owner']
incidents=[dict(zip(bugfields,[
 'KH-ENV-01','Sự cố truy cập chưa xác định nguyên nhân','Gián đoạn phản hồi đăng nhập hoặc báo sai trên demo',
 'Chưa xác định mức độ sản phẩm','P2 đề xuất','Không còn tái hiện trong kiểm tra lại','Initial login; KH-085',
 'Đăng nhập Employee ở lượt đầu; sau đó gọi POST report trên chính đơn 369 đã hủy',
 'Phản hồi HTTP xác định trong thời hạn client','Lượt đầu timeout đăng nhập; KH-085 không nhận được phản hồi HTTP; không có mã 5xx được ghi nhận',
 'initial-attempt/results.json; results.json#KH-085; retest-and-web.json#RT-002',
 'Chưa xác minh; không kết luận Azure SQL AutoPause hoặc lỗi ứng dụng',
 'Employee đăng nhập thành công ở lượt sau; RT-002 trả 409, thông báo chỉ báo sai đơn hoàn tất','Người vận hành đề xuất, chưa phân công chính thức']))]
csvout(ROOT/'bug-and-incident-register.csv',bugfields,incidents)
fixture={'label':'SQA-KH-20261122','environment':raw['webBaseUrl'],'branchId':f['ownBranchId'],'outsideBranchId':f['outsideBranchId'],
 'accounts':f['accounts'],'selectedCatalogData':data,
 'validOrderRequest':next(x['request'] for x in raw['results'] if x['id']=='KH-057'),
 'createdOrder':order,'finalStatus':f['finalOrder']['status'],
 'note':'No password or token. Existing accounts and catalog reused; only one synthetic order created and cancelled. Catalog IDs must be refreshed before rerunning.'}
(ROOT/'test-data.json').write_text(json.dumps(fixture,ensure_ascii=False,indent=2),encoding='utf8')

SHA=raw['sourceReferenceSha']; SOURCE=f'https://github.com/TN13007/BranchFlow/tree/{SHA}'
S1=f'{SOURCE}/docs/mvp-scope.md'; S2=f'{SOURCE}/src/BranchFlow.Application/Services/OrderService.cs'
S3='https://github.com/thuannguyen31241023190-ux/QA-QC/blob/nguyen-cong-thanh/bai-tap/walkthrough/ra-soat-luong-tao-don-thanh.md'
common=[('p','Người phụ trách Bá Thành Chí Khang • Nhóm 7 • Ngày tổng hợp 22/11/2026'),
        ('p','Phạm vi là đồ án SQA/QC trên BranchFlow đã có MVP và đã triển khai. Kết quả dưới đây là kiểm tra kỹ thuật bằng HTTP/API và form Web trả HTML từ máy chủ, không phải nghiệm thu người dùng hoặc kiểm thử giao diện tương tác.')]

def p(text): return ('p',text)
def h(text): return ('h',text)
def table(headers,rows):return ('table',(headers,rows))
def page():return ('page',None)

envrows=[['Web',raw['webBaseUrl']+'/login'],['API',raw['apiBaseUrl']],['Cách xác minh','HTTPS có kiểm tra chứng chỉ mặc định; HTTP API và form Web có CSRF'],
 ['Máy chạy kiểm tra',platform.platform()+'; Python '+platform.python_version()+' urllib'],
 ['Mã nguồn đối chiếu',SHA],['Phiên bản deploy','Chưa có xác nhận SHA hiện tại từ chủ triển khai'],
 ['Tài liệu deploy trước','Hồ sơ 19/11 ghi candidate 05c6b165132809958c69929b95efac900925043b; không mặc định vẫn là binary hiện tại'],
 ['Cơ sở dữ liệu','Tài liệu nguồn ghi Azure SQL BranchFlow_GroupDemo; chưa trực tiếp xác minh cấu hình hoặc sao lưu'],
 ['Tài nguyên đọc được',f"Employee thấy {f['menuSummary']['products']} món, {f['menuSummary']['toppings']} topping và {f['menuSummary']['noteGroups']} nhóm ghi chú tại BF-DEMO-01"]]

t06=[('title','T06 Môi trường và dữ liệu kiểm thử BranchFlow')]+common+[
 h('1 Kết quả chuẩn bị'),p('Đã xác minh truy cập Web và API, đăng nhập bốn vai trò, lập dữ liệu thử có thể tái sử dụng và hoàn tất vòng đời một đơn giả lập. Hồ sơ đủ để Thành tiếp tục thiết kế và thực thi ca trong phạm vi nhóm thống nhất. T06 vẫn cần nhóm trưởng xác nhận T01, SHA deploy và điều kiện khôi phục trước khi đóng task.'),
 table(['Thành phần','Thông tin xác minh hoặc nguồn'],envrows),page(),
 h('2 Tài khoản và phạm vi dữ liệu'),table(['Vai trò','Tên tài khoản thử','Phạm vi quan sát'],[
 ['Employee','demo.employee.a','BF-DEMO-01; từ chối kho và menu BF-DEMO-02'],['Admin Chi nhánh','demo.branchadmin.01','BF-DEMO-01; không tạo phân công'],
 ['Admin Tổng','demo.systemadmin','BF-DEMO-01, 02 và 03'],['Owner','demo.owner','Ba chi nhánh; không dùng API quản trị tài khoản hoặc tạo chi nhánh']]),
 p('Mật khẩu do thành viên cung cấp qua kênh riêng, không đưa vào tài liệu, kho mã hoặc minh chứng. Không tạo mới tài khoản, đổi phân quyền hay mật khẩu trong lượt chuẩn bị này.'),
 h('3 Bộ dữ liệu đã quan sát và đã dùng'),table(['Dữ liệu','Giá trị'],[
 ['Chi nhánh trong quyền','BF-DEMO-01, ID 1'],['Chi nhánh ngoài quyền','BF-DEMO-02, ID 2'],['Món và size',f"{data['productName']}; ProductSizeId {data['productSize']['id']}; {data['productSize']['sizeName']}; 22.000 đồng"],
 ['Topping','Demo - Pudding, ID 3, giá 8.000 đồng, tối đa 3 phần mỗi ly'],['Đơn giả lập',f"{order['code']}, ID {order['id']}"],
 ['Vòng đời đã xác minh','1 ly 30.000 đồng; sửa 2 ly 60.000 đồng; hủy có lý do; doanh thu về mức trước lượt thử'],['Tồn kho','So sánh 12 dòng tồn trước và sau bán; không tự động trừ nguyên liệu']]),
 p('test-data.json chứa payload hợp lệ và ID thực tế; results.json chứa các payload sai dữ liệu để kiểm tra biên. Trước lượt mới phải đọc lại menu, không mặc định ID hoặc giá còn giữ nguyên.'),page(),
 h('4 Hướng dẫn thiết lập và lặp lại'),p('Bước 1. Nhận phạm vi được duyệt, URL và SHA deploy từ người vận hành. Ghi ngày giờ, người thực hiện và phương pháp kiểm tra. Chỉ sử dụng tài khoản demo trong đúng môi trường đã thống nhất.'),
 p('Bước 2. Mở Web HTTPS, kiểm tra API không xác thực trả 401, đăng nhập theo từng vai trò và đọc phạm vi chi nhánh. Với kiểm thử UI, dùng trình duyệt thật và ghi phiên bản; lượt này chưa có bằng chứng UI.'),
 p('Bước 3. Đọc menu, chọn món và topping còn bán. Đặt tiền tố SQA-KH-ngày chạy trong lý do báo sai, sửa và hủy của chính đơn được tạo. Ghi mã đơn ngay khi nhận 201 để tránh gửi lại đơn khi kết quả chưa rõ.'),
 p('Bước 4. Chạy scripts/check_public.py với biến môi trường BRANCHFLOW_DEMO_PASSWORD đã cấp an toàn cho tiến trình. Không ghi giá trị vào file. Runner có thể tạo một đơn mới; đọc cảnh báo và xác nhận môi trường thử trước mỗi lượt. scripts/retest_and_web.py dành cho lượt đơn đã ghi trong results.json, không dùng làm runner tổng quát.'),
 p('Bước 5. Lưu JSON/CSV, đọc lại đơn và lịch sử; hủy đúng đơn giả lập đã tạo bằng lý do kiểm thử, đối chiếu doanh thu. Không xóa đơn hoặc reset dữ liệu dùng chung. Đăng xuất mọi phiên của runner.'),
 h('5 Khôi phục và điều kiện bàn giao'),p('Dữ liệu catalog và tồn kho được giữ nguyên. Đơn 369 giữ trạng thái CANCELLED và audit trail; không xóa bản ghi. Nếu phát hiện thao tác ngoài phạm vi, dừng runner, lưu mã đối tượng và nhờ chủ môi trường đối chiếu. Không tự khôi phục toàn DB dùng chung.'),
 p('Đối với restore drill, người quản trị DB xác minh backup hoặc Azure SQL PITR, phục hồi vào DB riêng, chạy kiểm tra tính toàn vẹn và smoke test trên bản sao. Chỉ ghi đạt khi có log thời điểm, nguồn backup, DB đích, kết quả đối chiếu và người xác nhận. Chưa thực hiện hoạt động này trong lượt hiện tại.'),
 p('Nguồn: '+S1+' ; docs/sprint5/Database-Demo-Operations.md tại cùng SHA; evidence/2026-11-22/results.json và retest-and-web.json. Không đưa bảng lương, điều chuyển, kiểm kê/duyệt hoặc kiểm tải mở rộng vào kết quả MVP.')]

t08=[('title','T08 Báo cáo lỗi và theo dõi kiểm tra lại')]+common+[
 h('1 Kết luận trong phạm vi kiểm tra'),p('Chưa xác nhận lỗi nghiệp vụ từ lượt HTTP/API này. Bộ chính có 96 kiểm tra: 95 đạt ở lần đầu, 1 không nhận phản hồi HTTP tại KH-085; kiểm tra lại RT-002 trả 409 đúng kỳ vọng. Có thêm 12 kiểm tra form Web, cookie và đăng xuất bằng HTTP, đều đạt. Không chuyển quan sát đọc mã thành lỗi đã tái hiện.'),
 h('2 Phân loại bản ghi'),table(['Loại','Số và trạng thái','Căn cứ'],[
 ['Lỗi sản phẩm xác nhận','0 trong phạm vi lượt thử','Không có kết quả sai kỳ vọng còn tồn tại sau retest'],['Sự cố truy cập','1 hồ sơ KH-ENV-01','Timeout đăng nhập ban đầu và gián đoạn phản hồi KH-085; nguyên nhân chưa rõ'],
 ['Giới hạn đăng nhập','429 theo cửa sổ giới hạn','Lượt chuẩn bị lặp nhiều lần; không gọi là lỗi sản phẩm'],['Quan sát Walkthrough','9 quan sát QS-01 đến QS-09 của Thành','Chờ phiên và xác minh; không đưa vào biểu đồ lỗi đã xác nhận']]),
 h('3 KH ENV 01 Gián đoạn phản hồi'),p('Môi trường: API Azure public, tài khoản demo.employee.a. Lượt đầu không nhận phản hồi đăng nhập trong thời hạn 45 giây. Tại KH-085, POST /api/orders/369/report trên đơn đã hủy không nhận được mã HTTP; ghi nhận khoảng 18,6 giây. Không ghi nhận 5xx, không có log máy chủ để xác định lớp gây lỗi.'),
 p('Kỳ vọng: đăng nhập có kết quả xác định; đơn đã hủy bị từ chối báo sai bằng 409. Thực tế kiểm tra lại: Employee đăng nhập được; RT-002 trả 409 với thông báo chỉ có thể báo sai đơn đã hoàn tất. Trạng thái theo dõi: không còn tái hiện trong lần kiểm tra lại, chưa xác nhận nguyên nhân.'),
 p('Ảnh hưởng cần xem xét: người dùng không biết yêu cầu đã hoàn tất hay chưa khi phản hồi bị mất. Mức độ sản phẩm chưa xác định; ưu tiên điều tra P2 là đề xuất. Không kết luận lỗi Azure SQL AutoPause hoặc lỗi mạng từ một lần timeout.'),page(),
 h('4 Quy trình quản lý lỗi'),p('Khi nhận kết quả T07, đối chiếu ca kiểm thử và phiên bản. Mỗi bug mới cần mã riêng, vai trò, môi trường, tiền điều kiện, payload hoặc dữ liệu, bước tái hiện, kỳ vọng, thực tế, mức độ, ưu tiên và minh chứng. Kiểm tra lỗi trùng trước khi tạo bản ghi mới.'),
 table(['Trạng thái','Điều kiện chuyển'],[['Mới','Đã có bước tái hiện và minh chứng'],['Đã xác nhận','Nhóm tái hiện và chấp nhận sai lệch so với yêu cầu'],['Đang xử lý','Có người phụ trách và phương án'],['Chờ kiểm thử lại','Có bản sửa với SHA hoặc release ID'],['Đóng','Kiểm tra lại đạt và có xác nhận review'],['Mở lại','Bản sửa chưa đạt hoặc hồi quy']]),
 p('Mức độ mô tả tác động: Critical nếu chặn nghiệp vụ cốt lõi hoặc vi phạm dữ liệu nghiêm trọng; Major nếu một luồng quan trọng sai nhưng có cách tránh; Minor nếu tác động cục bộ. Ưu tiên là thứ tự sửa theo rủi ro và nguồn lực, không tự đồng nhất với mức độ. Nhóm cần phê duyệt quy ước trước khi áp dụng chính thức.'),
 h('5 Kiểm tra lại và tài liệu bàn giao'),p('Với KH-085, giữ nguyên bản ghi gốc để không xóa lịch sử. effective-results.csv nối KH-085 với RT-002 và hiển thị kết quả mới nhất. Nhật ký initial-attempt và rate-limited-attempt là các lần chuẩn bị, không cộng vào mẫu số 108 của dashboard.'),
 p('Bàn giao: bug-and-incident-register.csv, results.json, retest-and-web.json, effective-results.csv và runner. Kết quả HTTP mã 400/403/409 chỉ được tính đạt khi đó là mã kỳ vọng cho ca âm; không coi mọi HTTP 4xx là lỗi.'),
 p('Còn chờ: nhật ký T07 chính thức, lỗi phát sinh mới, bản sửa cần retest và review nhóm trưởng. Không có căn cứ ghi task đã nghiệm thu hoặc toàn hệ thống không có lỗi.')]

improvements=[
 ['CI01','Chốt phiên bản deploy và phạm vi','P1 trước nghiệm thu','Thuận và vận hành đề xuất','Có SHA hoặc release ID, URL, ngày kiểm tra và quyết định T01'],
 ['CI02','Bổ sung UI và các ca chưa chạy','P1 trước báo cáo cuối','Thành phối hợp Khang đề xuất','Có ảnh hoặc trace UI; kiểm kho trên fixture riêng; truy vết T05 T07'],
 ['CI03','Chẩn đoán gián đoạn phản hồi','P2','Vận hành và lập trình viên đề xuất','Có log thời gian, mã liên hệ request và nguyên nhân được xác minh'],
 ['CI04','Làm rõ gửi lại yêu cầu và idempotency','P2 sau thống nhất yêu cầu','Nhóm tại Walkthrough','Quyết định nghiệp vụ; kiểm thử mất phản hồi trên môi trường riêng'],
 ['CI05','Làm rõ giới hạn lựa chọn ghi chú','P2 sau thống nhất yêu cầu','Thành cùng người trình bày','Đối chiếu MaxSelections với yêu cầu; ca phù hợp cấu hình'],
 ['CI06','Diễn tập khôi phục và bảo vệ fixture','P1 trước đóng T06','Quản trị DB đề xuất','Restore trên bản sao có log và smoke test, không ghi đè DB chung'],
 ['CI07','Chuẩn hóa dữ liệu thống kê và quản lý lỗi','P1 khi nhận T07','Khang phối hợp Thành','Mã ca, lần chạy, trạng thái, nguồn và thời điểm đầy đủ; không đếm trùng retest']]
t11=[('title','T11 Đề xuất cải tiến chất lượng BranchFlow')]+common+[
 h('1 Căn cứ và thứ tự ưu tiên'),p('Đề xuất tập trung vào khả năng chứng minh kết quả, độ phủ kiểm thử và xử lý tình huống kết quả không xác định. Lượt kỹ thuật mới nhất xác minh 108 kiểm tra theo kết quả cuối cùng; chưa có lỗi nghiệp vụ được xác nhận. Vì T09 chưa được bàn giao, thứ tự dưới đây là đề xuất để nhóm duyệt, không phải kế hoạch đã cam kết.'),
 table(['Mã','Hành động','Ưu tiên'],[[x[0],x[1],x[2]] for x in improvements]),
 h('2 Những kết luận đã có căn cứ'),p('Phân quyền trong mẫu thử đã chặn Employee và Admin Chi nhánh đọc kho ngoài BF-DEMO-01, chặn Owner thao tác quản trị và chặn vai trò khác Employee tạo đơn. Hệ thống từ chối dữ liệu sai, giữ snapshot giá, chặn báo sai trùng, chặn phiên bản sửa cũ, và loại đơn hủy khỏi doanh thu. Những hành vi này cần được giữ trong bộ hồi quy.'),
 p('Khoảng trống có bằng chứng: SHA deploy hiện tại chưa được xác nhận trực tiếp; T01/T05/T07/T09 vẫn đang theo dõi; chưa có UI tương tác, kiểm kho ghi dữ liệu hoặc restore drill trong lượt hiện tại. Sự cố truy cập đã hết ở lượt kiểm tra lại nhưng nguyên nhân chưa xác minh.'),page(),
 h('3 Kế hoạch hành động và tiêu chí kiểm chứng'),table(['Mã','Người dự kiến','Điều kiện xác minh'],[[x[0],x[3],x[4]] for x in improvements]),
 h('4 Phân tích nguyên nhân ở mức được hỗ trợ'),p('CI03: timeout có thể nằm ở đường truyền, máy chủ ứng dụng, phụ thuộc hoặc cơ sở dữ liệu. Đây là các giả thuyết để phân loại log, chưa phải kết luận. Đề nghị đối chiếu request timestamp với log App Service và SQL, thời gian truy vấn và tình trạng quota. Không thay đổi hạ tầng hay tăng gói dịch vụ trước khi có dữ liệu.'),
 p('CI04: quan sát QS-09 của Thành trên commit tham chiếu 8f56909 nêu câu hỏi về gửi lại POST khi phản hồi bị gián đoạn. Cần thống nhất yêu cầu: cơ chế khóa gửi phía Web có đủ cho MVP hay cần khóa yêu cầu phía API. Chưa coi việc không có khóa idempotency trong DTO là bug đã được nhóm xác nhận.'),
 p('CI05: QS-05 nêu khác biệt giữa MaxSelections và quy tắc một lựa chọn mỗi nhóm. Chỉ thay đổi sau khi xác nhận contract và dữ liệu hợp lệ. Không đưa nhóm ghi chú cấu hình khác vào DB dùng chung để chứng minh giả thuyết.'),page(),
 h('5 Nguồn lực và kiểm soát triển khai'),p('CI01 và CI07 chủ yếu cần đối chiếu tài liệu và đồng bộ dữ liệu. CI02 cần máy có trình duyệt và fixture riêng. CI03 và CI06 cần người có quyền vận hành. CI04 và CI05 có thể cần thay đổi mã, migration hoặc test bổ sung sau khi yêu cầu được chốt. Chưa ước lượng effort hoặc chi phí khi chưa có người nhận và phạm vi chính thức.'),
 p('Triển khai theo từng thay đổi độc lập, review trước khi hợp nhất, chạy lại các ca liên quan và bộ hồi quy cốt lõi. Với thay đổi dữ liệu hoặc hạ tầng, xác nhận backup và rollback trên đúng môi trường trước khi áp dụng. Không tự tăng quyền, đổi mật khẩu hoặc reset database để hoàn tất báo cáo.'),
 h('6 Cách đánh giá hiệu quả'),table(['Chỉ số','Cách tính và điều kiện'],[
 ['Tỷ lệ thực thi','Số ca có kết quả cuối cùng trên tổng ca thuộc phạm vi đã duyệt; ghi riêng NotRun và Blocked'],['Tỷ lệ đạt','Pass chia Pass cộng Fail; không đưa NotRun vào mẫu số; công bố cả số lượng'],
 ['Khả năng truy vết','Số bản ghi có yêu cầu, ca, phiên bản và minh chứng trên tổng bản ghi được rà soát'],['Kiểm chứng khắc phục','Lỗi đã có bản sửa được retest đạt trên tổng lỗi đã nhận bản sửa; chưa có dữ liệu thì để không áp dụng'],
 ['Khôi phục','Có kết quả restore và smoke test trên bản sao; không công bố RTO/RPO đạt khi chưa đo']]),
 p('Nhóm phê duyệt mục tiêu và ngưỡng trước khi đo; không cam kết tăng hiệu quả hay giảm lỗi theo phần trăm khi chưa có baseline. Kết quả 108 kiểm tra không phải mức độ hoàn thành của cả 39 FR lịch sử.'),
 p('Nguồn: evidence/2026-11-22/results.json, retest-and-web.json; tài liệu MVP tại '+S1+'; quan sát chuẩn bị của Thành tại '+S3+'.')]

t13=[('title','T13 Dashboard kết quả kiểm tra BranchFlow')]+common+[
 h('1 Kết quả tổng hợp'),p('Dashboard dashboard.html là tệp độc lập, mở cục bộ, không gửi dữ liệu ra ngoài và không cần dịch vụ hosting. Nội dung nhúng từ dashboard-data.json. Có tìm kiếm, lọc nhóm, vai trò, kết quả và tải CSV theo bộ lọc.'),
 table(['Chỉ số','Giá trị và cách hiểu'],[['Kiểm tra chính HTTP API','96 bản ghi KH-001 đến KH-096'],['Lần đầu của bộ chính','95 đạt, 1 gián đoạn phản hồi'],['Kết quả cuối của bộ chính','96 đạt sau khi KH-085 được xác minh lại bằng RT-002'],['Web qua HTTP','12 kiểm tra bổ sung, đều đạt'],['Tổng mẫu kỹ thuật','108 kiểm tra riêng biệt; 108 đạt theo kết quả cuối'],['Lỗi nghiệp vụ xác nhận','0 trong phạm vi mẫu; không phải kết luận không có lỗi toàn hệ thống'],['Thời điểm chốt',extra[-1]['checkedAtUtc']],['SHA deploy','Chưa xác nhận; không dùng SHA source main làm SHA binary']]),
 h('2 Phân bố theo nhóm'),table(['Nhóm','Số kiểm tra'],[[k,str(v)] for k,v in groups.items()]),page(),
 h('3 Quy tắc tính và đọc biểu đồ'),p('Tổng 108 là các phép kiểm kỹ thuật, bao gồm kiểm tra mã HTTP và assertion trên dữ liệu trả về. Không gọi đây là 108 test case T05 được nhóm duyệt. Mỗi ID xuất hiện một lần trong bảng kết quả mới nhất. Một ca âm trả 403 hoặc 409 đúng kỳ vọng vẫn là PASS.'),
 p('Tỷ lệ đạt bộ đã thực thi = Pass / (Pass + Fail). Chỉ số này không bao gồm ca NotRun hoặc Blocked. Với ca có gián đoạn, lần đầu vẫn nằm trong nhật ký gốc; bảng hiệu lực nối tới retest cụ thể. Hai lượt chuẩn bị đăng nhập và các bước tạo phiên phục vụ retest không cộng lại vào mẫu số.'),
 p('Biểu đồ nhóm giúp nhận biết phân bố phép kiểm, không đo độ phủ yêu cầu. Dashboard luôn hiển thị giới hạn UI, T07, restore và kho ghi dữ liệu. Không có biểu đồ mức độ lỗi vì chưa có bug sản phẩm được xác nhận; số 0 không được hiển thị thành bảo đảm chất lượng toàn diện.'),
 h('4 Cập nhật khi nhận kết quả T07'),p('Nhận nhật ký chính thức có CaseId, RunId, RequirementId, phiên bản, môi trường, kết quả, thời điểm và đường dẫn minh chứng. Giữ các lần chạy trước; chỉ chọn lần hợp lệ cuối cho cùng ca và phiên bản. Không nhập kết quả local vào nhóm Azure public.'),
 p('Cập nhật JSON/CSV nguồn rồi chạy lại build_handoff.py để sinh dashboard và tài liệu. Bổ sung đối chiếu dữ liệu với Thành trước khi dùng trong báo cáo cuối. Nếu có bug mới, liên kết mã bug và mức độ đã thống nhất; giữ sự cố môi trường tách khỏi lỗi sản phẩm.'),
 h('5 Minh chứng và giới hạn'),p('Tệp nguồn: results.json; retest-and-web.json; effective-results.csv; dashboard-data.json. Dữ liệu đơn: '+order['code']+' ở BF-DEMO-01, đã hủy; doanh thu sau hủy bằng mức trước lượt thử.'),
 p('Chưa hoàn tất: tích hợp T07 chính thức, UI tương tác và responsive, nhập xuất kho trên fixture riêng, thiết bị thật, tải và diễn tập khôi phục. Các phần này chưa được suy thành đạt từ kiểm tra HTTP. Dashboard là sản phẩm kỹ thuật đã tạo, còn cần nhóm review và cập nhật đầu vào để chốt T13.')]

t18=[('title','Chương 5 Giải pháp cải tiến và kế hoạch triển khai'),
 p('Người biên soạn Bá Thành Chí Khang • Nhóm 7 • Cập nhật 22/11/2026'),
 h('5 1 Cơ sở lựa chọn giải pháp'),p('BranchFlow được tái sử dụng từ đồ án môn Quản lý dự án và đã được triển khai làm đối tượng đánh giá chất lượng. Hoạt động của học phần SQA/QC tập trung vào xác minh yêu cầu, kiểm thử, ghi nhận lỗi, phân tích và đề xuất cải tiến. Chương này sử dụng kết quả kỹ thuật thực thi trên bản demo Azure cùng phạm vi MVP hiện hành để xây dựng kế hoạch cải tiến; các đề xuất cần được đối chiếu với đánh giá chất lượng T09 trước khi chốt báo cáo.'),
 p('Lượt kiểm tra ngày 22/11/2026 có 96 phép kiểm HTTP/API và 12 phép kiểm form Web bằng HTTP. Bộ chính có 95 kết quả đạt ở lần đầu và một lần gián đoạn phản hồi. Kiểm tra lại của trường hợp đó trả 409 đúng kỳ vọng, đưa kết quả cuối của bộ kỹ thuật lên 108/108 đạt. Các phép kiểm gồm cả mã phản hồi và assertion, không thay thế bộ test case được nhóm duyệt hoặc nghiệm thu người dùng.'),
 p('Lượt thử đã tạo một đơn tại BF-DEMO-01, đọc lại snapshot, báo sai, chặn báo sai trùng, sửa số ly có lý do, chặn phiên bản cũ, hủy đơn và đối chiếu doanh thu. Số tồn trước và sau bán không thay đổi, phù hợp quy tắc nhập xuất kho thủ công của MVP. Chưa có lỗi nghiệp vụ được xác nhận trong phạm vi mẫu này.'),
 p('Giới hạn quan trọng là chưa xác nhận SHA deploy hiện tại, chưa có kết quả T07 và T09 chính thức, chưa kiểm thử giao diện tương tác, nhập xuất kho có ghi dữ liệu hoặc khôi phục trên bản sao. Do đó, ưu tiên đầu tiên là hoàn thiện khả năng truy vết và các bằng chứng còn thiếu, đồng thời duy trì các hành vi đã được xác minh.'),page(),
 h('5 2 Hoàn thiện quản lý phiên bản và bằng chứng'),p('Mỗi lượt đánh giá cần gắn với một phiên bản có thể truy vết. Đề nghị người vận hành cung cấp release ID hoặc SHA từ hồ sơ deploy cùng URL Web/API và thời điểm phát hành. Mã nguồn main được đọc trong lần này ở SHA '+SHA+' chỉ là nguồn tham chiếu; không tự chứng minh binary Azure đang chạy tương ứng.'),
 p('Nhóm trưởng xác nhận phạm vi T01 bằng danh sách luồng, vai trò, phiên bản và nội dung loại trừ. Test case và nhật ký thực thi cần tham chiếu mã yêu cầu đã được chốt. Tài liệu MVP lịch sử không được dùng để kết luận các chức năng bảng lương, điều chuyển, kiểm kê/duyệt hoặc dashboard nâng cao đã được kiểm thử.'),
 p('Đề nghị dùng một cấu trúc bản ghi thống nhất gồm RequirementId, CaseId, RunId, môi trường, phiên bản, dữ liệu, kỳ vọng, thực tế, trạng thái, thời điểm và minh chứng. Với lỗi, bổ sung BugId và liên kết bản sửa. Giữ nguyên lần chạy trước, dùng bản ghi retest để cập nhật trạng thái hiệu lực thay vì sửa kết quả gốc.'),
 p('Điều kiện kiểm chứng là một người khác có thể lấy đúng phiên bản, tài khoản thử, dữ liệu và runner để lặp lại phép kiểm, đối chiếu kết quả và giải thích vì sao ca đạt, không đạt hoặc bị chặn. Chưa đặt mục tiêu phần trăm về truy vết khi danh mục ca chính thức chưa được nhóm xác nhận.'),
 h('5 3 Bổ sung độ phủ kiểm thử'),p('Cần bổ sung UI tương tác trên trình duyệt thật, đặc biệt thao tác giỏ hàng, giới hạn topping, báo sai, sửa/hủy và đăng nhập lại sau gián đoạn. Ghi viewport, phiên bản trình duyệt và ảnh hoặc trace cho từng luồng. HTML trả từ máy chủ và form HTTP không đủ chứng minh các nút tương tác Blazor hoạt động đúng hoặc giao diện trên điện thoại không bị che khuất.'),page(),
 p('Với kho, bộ hiện tại chỉ đọc tồn và đối chiếu bán hàng không tự trừ nguyên liệu. Nhập xuất hợp lệ, xuất vượt tồn và xung đột phiên bản cần fixture riêng, số dư trước/sau và lịch sử giao dịch. Không thay đổi dữ liệu tồn dùng chung chỉ để tăng số ca đạt. Cần phối hợp Thành đưa các ca này vào T05/T07 và xác định điều kiện dọn dữ liệu.'),
 p('Phân quyền cần tiếp tục mở rộng theo dữ liệu đủ điều kiện, như đơn của một Employee khác cùng chi nhánh, tài khoản bị khóa hoặc phân công hết hiệu lực. Lượt thử với bốn vai trò không tự bao phủ toàn bộ tổ hợp tài khoản và trạng thái. Không tạo người dùng hoặc thay quyền trên môi trường chung khi chưa có kế hoạch fixture.'),
 h('5 4 Xử lý gián đoạn và làm rõ hợp đồng nghiệp vụ'),p('Sự cố KH-ENV-01 ghi nhận không nhận phản hồi ở đăng nhập ban đầu và một yêu cầu báo sai trên đơn đã hủy. Kiểm tra lại thành công nhưng chưa có log máy chủ để xác định nguyên nhân. Đề xuất đối chiếu thời điểm request với log App Service và phụ thuộc, ghi request ID, timeout phía client và tình trạng truy vấn. Chưa có cơ sở kết luận do AutoPause hoặc đề nghị nâng cấu hình trả phí.'),
 p('Quan sát QS-09 của Thành đặt câu hỏi về gửi lại yêu cầu tạo đơn khi mất phản hồi sau commit. Nhóm cần quyết định yêu cầu MVP và cơ chế xử lý kết quả chưa xác định. Có thể cân nhắc khóa gửi ở Web, kiểm tra lịch sử trước khi tạo lại hoặc idempotency key phía API; lựa chọn cụ thể phụ thuộc rủi ro và effort được duyệt. Cần thử nghiệm mất phản hồi trên môi trường riêng trước khi kết luận cơ chế hiện tại không đạt.'),
 p('Quan sát QS-05 về MaxSelections cũng cần đối chiếu yêu cầu trước khi sửa. Nếu nghiệp vụ luôn giới hạn một ghi chú mỗi nhóm, chuẩn hóa contract và cấu hình để tránh cách hiểu khác nhau. Nếu cho phép nhiều lựa chọn, cần sửa validation, giao diện và kiểm thử đồng bộ. Nội dung này là đề xuất làm rõ, chưa phải kết quả sửa lỗi đã thực hiện.'),page(),
 h('5 5 Kế hoạch triển khai theo điều kiện'),table(['Giai đoạn','Công việc và đầu ra','Điều kiện chuyển'],[
 ['A Chốt đầu vào','Xác nhận T01, SHA deploy, nguồn dữ liệu T07/T09 và quyền dùng fixture','Có xác nhận của nhóm trưởng và vận hành'],
 ['B Bổ sung minh chứng','Chạy UI, các ca kho và phân quyền còn thiếu; đối chiếu timeout','Có dữ liệu và log truy vết được'],
 ['C Thống nhất thay đổi','Rà soát QS-05, QS-09 trong Walkthrough; quyết định phạm vi sửa','Có quyết định, người nhận, effort và rollback'],
 ['D Thực hiện và hồi quy','Thay đổi độc lập qua review; retest và chạy lại ca liên quan','Kết quả đạt trên đúng release; review xác nhận'],
 ['E Chốt hồ sơ','Cập nhật dashboard, Chương 5, danh mục lỗi và bàn giao','Các giới hạn còn lại được công khai và chấp thuận']]),
 p('Giai đoạn A và B nên hoàn thành trước khi chốt báo cáo theo mốc nhóm 06/12/2026. Đây là thứ tự đề xuất, không tự phân công hoặc cam kết thời lượng cho thành viên khác. Phiên Walkthrough hiện dự kiến 08:00 ngày 17/12/2026 là mốc bài tập riêng; cần nhóm xác nhận thời hạn học phần, không mặc định kéo dài hạn đồ án.'),
 p('Khang tổng hợp môi trường, lỗi, dashboard và Chương 5. Thành cung cấp ca và nhật ký; Thuần cung cấp đánh giá; nhóm trưởng chốt phạm vi, ưu tiên và review. Người vận hành chịu trách nhiệm bằng chứng deploy và khôi phục. Các vai trò phối hợp này là đề xuất theo phân công hiện có, chưa thay thế sự nhận việc thực tế.'),
 h('5 6 An toàn dữ liệu và khả năng khôi phục'),p('Bảo toàn dữ liệu demo dùng chung. Ghi mã đối tượng tạo mới, dùng lý do kiểm thử rõ ràng và chỉ dọn đúng fixture của lượt chạy. Đơn 369 được hủy để loại khỏi doanh thu nhưng giữ lịch sử. Không reset DB, đổi mật khẩu dùng chung hoặc ghi đè danh mục để thuận tiện chạy test.'),
 p('Trước thay đổi có rủi ro, chủ DB xác minh backup/PITR và diễn tập restore vào DB riêng. Bằng chứng cần có thời điểm backup, điểm phục hồi, tên bản sao, kết quả kiểm tra toàn vẹn và smoke test. Chỉ công bố thời gian khôi phục hoặc mức mất dữ liệu sau khi đo; quy trình viết sẵn chưa chứng minh đã restore thành công.'),page(),
 h('5 7 Theo dõi và đánh giá hiệu quả'),table(['Chỉ số','Định nghĩa','Lưu ý'],[
 ['Tỷ lệ thực thi','Ca có kết quả trên tổng ca đã duyệt','Công bố riêng NotRun và Blocked'],['Tỷ lệ đạt','Pass chia Pass cộng Fail','Đếm kết quả hiệu lực, giữ lịch sử retest'],
 ['Lỗi còn mở','Bug xác nhận chưa đóng theo mức độ','Không cộng nghi vấn đọc mã hoặc lỗi runner'],['Retest bản sửa','Bản sửa đã kiểm tra lại đạt trên tổng bản sửa nhận được','Chưa có bản sửa thì để không áp dụng'],
 ['Truy vết','Bản ghi có đủ yêu cầu, phiên bản và minh chứng','Đối chiếu toàn bộ mẫu đã thống nhất'],['Khôi phục','Kết quả restore và smoke test trên bản sao','Không có phép đo thì không ghi đạt RTO RPO']]),
 p('Baseline hiện tại chỉ mô tả mẫu kỹ thuật ngày 22/11. Khi có kết quả T07 và đánh giá T09, nhóm cần đối chiếu cách tính trước khi ghép vào báo cáo cuối. Không cộng 108 phép kiểm với các số lần chạy test lịch sử hoặc các lượt responsive của môn trước để tạo tổng số ca mới.'),
 p('Việc triển khai được xem xét hoàn tất theo từng đề xuất khi có đầu ra, kiểm tra lại, người review và quyết định chấp nhận. Cải tiến được đề xuất trong chương này chưa phải tính năng đã triển khai hoặc hiệu quả đã đạt. Các giới hạn chưa kiểm thử cần tiếp tục xuất hiện trong kết luận chất lượng.'),
 h('Nguồn đối chiếu'),p('Nhóm BranchFlow (2026), Phạm vi MVP, mã nguồn tham chiếu '+SHA+', '+S1+'.'),
 p('Nhóm 7 (2026), Nhật ký kiểm tra kỹ thuật ngày 22/11, results.json, retest-and-web.json và effective-results.csv, kèm bộ sản phẩm bàn giao.'),
 p('Nguyễn Công Thành (2026), Rà soát yêu cầu và mã luồng tạo đơn, quan sát chuẩn bị BT06 trên commit 8f56909e3088f2d9712ef65f5ddaab11275d64ea, '+S3+'.')]

qs=[('QS-01','W03','Claim sub và kiểm tra danh tính'),('QS-02','W04','Body null và kiểm tra phòng thủ tầng dịch vụ'),('QS-03','W05 W15','Kiểm tra cấu trúc trước khi mở giao dịch'),('QS-04','W08','Ngưỡng số lượng và tính duy nhất ProductSizeId'),('QS-05','W10','Quy tắc MaxSelections của ghi chú'),('QS-06','W12','Thông điệp tràn số và tính lại tổng'),('QS-07','W15','Rollback khi lỗi kết nối'),('QS-08','W16','Xử lý ngoại lệ và thông tin trả ra'),('QS-09','W17','Gửi lại yêu cầu khi mất phản hồi')]
csvout(BT/'so-van-de-chuan-bi.csv',['id','checklist','subject','sourceVersion','status','decision','assignee','due','evidence'],[
 dict(id=x[0],checklist=x[1],subject=x[2],sourceVersion='8f56909e3088f2d9712ef65f5ddaab11275d64ea',status='Quan sát độc lập của Thành chờ thảo luận',decision='',assignee='',due='',evidence=S3) for x in qs])
bt07=[('title','BT07 Hồ sơ thư ký Walkthrough luồng tạo đơn'),p('Bá Thành Chí Khang • Nhóm 7 • Chuẩn bị ngày 22/11/2026'),
 h('1 Trạng thái hồ sơ'),p('Đã chuẩn bị mẫu biên bản, sổ vấn đề và quy trình theo dõi dựa trên kế hoạch BT04 và phần rà soát BT06 của Thành. Chưa có phiên thực tế, người tham dự, ý kiến hoặc kết luận nhóm để ghi vào biên bản. BT07 chưa thể đóng ở thời điểm này.'),
 table(['Thông tin dự kiến','Nội dung'],[['Lịch','08:00 ngày 17/12/2026 giờ Việt Nam; cần xác nhận'],['Nền tảng và link','Chưa xác nhận'],['Điều phối','Nguyễn Đặng Hòa Thuận'],['Trình bày','Nguyễn Phước Thuần'],['Rà soát','Nguyễn Công Thành'],['Thư ký','Bá Thành Chí Khang'],['Phiên bản chuẩn bị','8f56909e3088f2d9712ef65f5ddaab11275d64ea'],['Đối chiếu trước phiên','main hiện đọc ở '+SHA+'; chưa thay phiên bản đã chọn cho Walkthrough']]),
 h('2 Chuẩn bị trước phiên'),p('Nhận xác nhận lịch, nền tảng, phạm vi và phiên bản từ người điều phối. Đọc kế hoạch và 18 mục W01 đến W18. Chuẩn bị sổ QS-01 đến QS-09 và CH-01 đến CH-06 của Thành. Giữ chúng ở trạng thái quan sát/câu hỏi, không đánh dấu checklist đạt trước phiên.'),
 p('Không đưa mật khẩu, token hoặc dữ liệu thật vào chia sẻ màn hình, bản ghi và ảnh. Nếu phiên được ghi âm/ghi hình, nhóm thống nhất cách lưu và người được truy cập. Tài liệu biên bản không tự xác nhận sự tham dự từ phân công dự kiến.'),page(),
 h('3 Mẫu biên bản để điền trong phiên'),table(['Trường','Ghi nhận thực tế'],[['Bắt đầu và kết thúc','Chưa có'],['Hình thức và liên kết','Chưa có'],['Người tham dự và vai trò thực tế','Chưa có'],['Phiên bản tài liệu và mã','Chưa xác nhận trong phiên'],['Tình huống tạo đơn hợp lệ','Chưa diễn ra'],['Tình huống quyền và dữ liệu sai','Chưa diễn ra'],['Tình huống lỗi lưu và gửi lại','Chưa diễn ra'],['Ý kiến và quyết định nhóm','Chưa có'],['Mã vấn đề được chấp nhận','Chưa có'],['Người xử lý và hạn thống nhất','Chưa có'],['Minh chứng và vị trí','Chưa có'],['Người kiểm tra biên bản','Chưa xác nhận']]),
 h('4 Sổ vấn đề chuẩn bị'),table(['Quan sát','Checklist','Nội dung thảo luận'],[[a,b,c] for a,b,c in qs]),
 p('Mỗi dòng trong so-van-de-chuan-bi.csv giữ nguồn phiên bản và trạng thái chờ thảo luận. Các cột quyết định, người nhận, hạn và kết quả kiểm chứng để trống cho dữ liệu thực tế. Không nhận các quan sát này là lỗi mới do Khang phát hiện.'),page(),
 h('5 Cách ghi và theo dõi trong phiên'),p('Ghi thời điểm và người phát biểu khi có ý kiến; gắn từng vấn đề với vị trí mã, phiên bản và checklist. Phân biệt câu hỏi, quan sát và lỗi được xác nhận. Khi nhóm thống nhất, ghi quyết định và người nhận thực tế; chỉ ghi hạn khi người nhận và điều phối đã chốt.'),
 p('Cuối phiên, đọc lại danh sách quyết định để người tham dự xác nhận. Không tự suy diễn sự im lặng là chấp thuận. Sau phiên, gửi bản biên bản để kiểm tra, lưu chỉnh sửa và liên kết thay đổi có thật. Với vấn đề cần kiểm thử, tạo yêu cầu kiểm chứng riêng có môi trường và bằng chứng.'),
 h('6 Điều kiện hoàn tất BT07'),p('Có phiên thật, thời gian và danh sách tham dự thực tế; có nội dung đã rà soát, ý kiến/quan sát, quyết định hoặc câu hỏi chưa giải quyết; sổ vấn đề có người xử lý và trạng thái theo thống nhất; có minh chứng phù hợp và review biên bản. Việc chuẩn bị đầy đủ biểu mẫu chưa thay thế các điều kiện này.'),
 p('Các câu hỏi cần chốt trước phiên: giữ hay đổi commit tham chiếu; mối quan hệ giữa lịch 17/12 và hạn học phần; nền tảng, link họp và tài liệu đã gửi. Nội dung kỹ thuật lấy từ phần rà soát của Thành gồm CH-01 đến CH-06, không tự điền câu trả lời.'),
 p('Nguồn: kế hoạch và checklist BT04 đã được duyệt phần chuẩn bị; bản rà soát BT06 của Thành ngày 21/11/2026. Báo cáo này không xác nhận đã tổ chức họp hoặc ghi nhận mức đóng góp đã hoàn thành.')]

handoff=[('title','Báo cáo bàn giao công việc của Khang'),p('Bá Thành Chí Khang • Nhóm 7 • Ngày 22/11/2026'),h('1 Kết quả đã thực hiện'),
 p('Đã tạo bộ sản phẩm cho T06, T08, T11, T13, T18 và hồ sơ chuẩn bị BT07. Đã chạy kiểm tra kỹ thuật trên demo Azure, có 108 kết quả cuối cùng đạt trong phạm vi HTTP/API và form Web. Chưa có lỗi nghiệp vụ xác nhận trong mẫu; giữ nguyên nhật ký sự cố truy cập và kết quả kiểm tra lại.'),
 table(['Task','Sản phẩm','Phần còn chờ'],[['T06','Môi trường, tài khoản, dữ liệu, runner, hướng dẫn khôi phục','T01, SHA deploy và restore drill'],['T08','Sổ lỗi/sự cố, quy trình và liên kết retest','Nhật ký T07, lỗi mới và review'],['T11','7 đề xuất có căn cứ, ưu tiên và điều kiện kiểm chứng','T09 và nhóm chốt nguồn lực'],['T13','Dashboard tương tác cục bộ, JSON và CSV nguồn','Nhập T07 chính thức và review'],['T18','Chương 5 có kế hoạch triển khai, chỉ số và giới hạn','T09, quyết định ưu tiên và đồng bộ báo cáo'],['BT07','Mẫu biên bản và sổ 9 quan sát của Thành','Phiên thật, biên bản và xác nhận nhóm']]),
 h('2 Dữ liệu đã thay đổi'),p('Chỉ tạo đơn giả lập '+order['code']+' ID 369; báo sai, sửa từ một lên hai ly và hủy chính đơn này có lý do SQA-KH-20261122. Đơn giữ trạng thái CANCELLED và lịch sử; doanh thu trở về mức trước thử. Không sửa catalog, tồn kho, tài khoản, phân công hoặc cấu hình DB.'),
 h('3 Cách đọc số liệu'),p('Bộ chính: 96 phép kiểm, lần đầu 95 PASS và một lỗi nhận phản hồi không xác định; retest RT-002 xác minh đúng 409. Bổ sung 12 phép kiểm Web qua HTTP. Không cộng các lượt chuẩn bị đăng nhập, bước tạo phiên retest hoặc kết quả lịch sử vào 108. Đây không phải 108 test case chức năng đã được duyệt hoặc kết luận toàn hệ thống không có lỗi.'),page(),
 h('4 Những phần chưa hoàn tất'),table(['Mã','Việc còn chờ','Điều kiện'],[[x[0],x[2],x[4]] for x in pending]),
 h('5 Trạng thái bàn giao'),p('Nhánh được sử dụng là ba-thanh-chi-khang; không tạo nhánh mới hoặc sửa sản phẩm của thành viên khác. Bản DOCX, dữ liệu và dashboard được đóng gói cùng mã nguồn tài liệu để review. Liên kết GitHub và Drive thực tế được ghi trong delivery-links.json khi thao tác lưu hoàn tất.'),
 p('Trang quản lý hiện yêu cầu đăng nhập để gửi báo cáo hoặc cập nhật trạng thái. Không tự đánh dấu Hoàn thành khi còn đầu vào phụ thuộc hoặc chưa có review. Mẫu báo cáo từng task trong report-drafts.json nêu rõ sản phẩm, bằng chứng và phần còn chờ để Khang gửi sau khi đăng nhập.')]

def mdtext(blocks):
    out=[]
    for typ,val in blocks:
        if typ=='title':out.append('# '+val)
        elif typ=='h':out.append('## '+val)
        elif typ=='p':out.append(val)
        elif typ=='table':
            headers,rows=val;out+=['| '+' | '.join(headers)+' |','| '+' | '.join('---' for _ in headers)+' |']
            out+=['| '+' | '.join(str(c).replace('|','/').replace('\n',' ') for c in row)+' |' for row in rows]
        elif typ=='page':out.append('')
        out.append('')
    return '\n'.join(out)

def docout(name,blocks,directory=OUTPUT):
    d=Document();sec=d.sections[0];sec.page_height=Cm(29.7);sec.page_width=Cm(21)
    sec.top_margin=Cm(3.5);sec.bottom_margin=Cm(3);sec.left_margin=Cm(3.5);sec.right_margin=Cm(2)
    for st in ['Normal','Title','Heading 1','Heading 2']:
        s=d.styles[st];s.font.name='Times New Roman';s.font.color.rgb=RGBColor(0,0,0)
        s.font.size=Pt(13 if st=='Normal' else (18 if st=='Title' else 14))
        s.paragraph_format.line_spacing=1.5;s.paragraph_format.space_after=Pt(6)
        fonts=s.element.get_or_add_rPr().find(qn('w:rFonts'))
        for key in list(fonts.attrib):
            if key.endswith('Theme'):del fonts.attrib[key]
        for key in ('ascii','hAnsi','eastAsia','cs'):fonts.set(qn('w:'+key),'Times New Roman')
    for style in d.styles:
        for border in list(style.element.findall('.//'+qn('w:pBdr'))):border.getparent().remove(border)
    d.styles['Title'].paragraph_format.alignment=WD_ALIGN_PARAGRAPH.CENTER
    d.core_properties.author='Bá Thành Chí Khang';d.core_properties.title=blocks[0][1]
    for typ,val in blocks:
        if typ=='page':continue
        elif typ=='title':d.add_paragraph(val,'Title')
        elif typ=='h':d.add_paragraph(val,'Heading 1')
        elif typ=='p':
            pp=d.add_paragraph(val);pp.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY
        elif typ=='table':
            headers,rows=val;t=d.add_table(rows=1, cols=len(headers));t.style='Table Grid'
            for i,txt in enumerate(headers):t.rows[0].cells[i].text=txt
            pr=t.rows[0]._tr.get_or_add_trPr();rep=OxmlElement('w:tblHeader');pr.append(rep)
            for row in rows:
                cells=t.add_row().cells
                for i,txt in enumerate(row):cells[i].text=str(txt)
            for n,row in enumerate(t.rows):
                pr=row._tr.get_or_add_trPr();nonsplit=OxmlElement('w:cantSplit');pr.append(nonsplit)
                for cell in row.cells:
                    for para in cell.paragraphs:
                        para.paragraph_format.line_spacing=1.1;para.paragraph_format.space_after=Pt(4);para.paragraph_format.space_before=Pt(4)
                        if n==0:para.paragraph_format.keep_with_next=True
                        for run in para.runs:run.font.size=Pt(11);run.font.name='Times New Roman';run.bold=n==0
            d.add_paragraph().paragraph_format.space_after=Pt(0)
    footer=sec.footer.paragraphs[0];footer.alignment=WD_ALIGN_PARAGRAPH.RIGHT
    r=footer.add_run();fld=OxmlElement('w:fldSimple');fld.set(qn('w:instr'),'PAGE');r._r.addnext(fld)
    for border in list(d.element.findall('.//'+qn('w:pBdr'))):border.getparent().remove(border)
    path=directory/(name+'.docx');d.save(path);(directory/(name+'.md')).write_text(mdtext(blocks),encoding='utf8')
    return path

for name,blocks in [('T06_MoiTruong_DuLieuThu_Khang',t06),('T08_BugReport_Khang',t08),('T11_DeXuatCaiTien_Khang',t11),('T13_HuongDanDashboard_Khang',t13),('T18_Chuong5_Khang',t18),('BaoCaoBanGiao_Khang',handoff)]:docout(name,blocks)
docout('BT07_HoSoThuKy_Khang',bt07,BT)

drafts=[]
for task,summary in [
 ('T06','Đã xác minh bốn vai trò qua HTTP/API và form Web, lập cấu hình môi trường, danh mục tài khoản không lộ mật khẩu, dữ liệu thử, runner và hướng dẫn khôi phục. Tạo và hủy đúng đơn BF-DEMO-01-20261122-0001; không thay đổi catalog hoặc tồn kho. Còn chờ T01, xác nhận SHA deploy và restore drill.'),
 ('T08','Đã lập Bug Report và sổ sự cố, giữ nhật ký KH-085 và retest RT-002 đúng 409. Chưa xác nhận bug nghiệp vụ trong mẫu. Bộ chính có 95/96 đạt lần đầu và 96/96 sau retest; 12 phép kiểm Web HTTP bổ sung đạt. Còn chờ nhật ký T07 chính thức và review; không coi timeout hoặc 429 là bug đã xác nhận.'),
 ('T11','Đã lập bảy đề xuất có căn cứ, ưu tiên, người dự kiến và tiêu chí kiểm chứng. Phân biệt quan sát đọc mã với lỗi thực thi; chưa khẳng định hiệu quả đã đạt. Còn chờ T09 và nhóm chốt nguồn lực, ưu tiên.'),
 ('T13','Đã tạo dashboard.html tự chứa có lọc, tìm kiếm và xuất CSV; có JSON/CSV nguồn và hướng dẫn tính. 108 phép kiểm kỹ thuật có kết quả cuối đạt; giữ riêng retest và lượt chuẩn bị, không đồng nhất 108 với bộ T05. Còn chờ tích hợp T07 chính thức và review.'),
 ('T18','Đã soạn Chương 5 với căn cứ, giải pháp, thứ tự triển khai, trách nhiệm đề xuất, chỉ số, rollback và giới hạn. Chưa mô tả đề xuất là đã triển khai. Còn chờ T09, quyết định nguồn lực và đồng bộ báo cáo.'),
 ('BT07','Đã chuẩn bị mẫu biên bản, sổ QS-01 đến QS-09 và quy trình theo dõi từ phần BT06 của Thành; giữ trạng thái quan sát độc lập. Chưa có phiên Walkthrough hoặc người tham dự thực tế. BT07 chưa hoàn thành; cần xác nhận lịch 08:00 ngày 17/12/2026 và tổ chức phiên.')]:
    drafts.append({'task_id':task,'author':'Bá Thành Chí Khang','summary':summary,'github_url':'PENDING_DELIVERY','drive_url':'PENDING_DELIVERY','suggested_status':'Đang làm hoặc Bị chặn; chưa Hoàn thành','submission':'NOT_SUBMITTED'})
(ROOT/'report-drafts.json').write_text(json.dumps(drafts,ensure_ascii=False,indent=2),encoding='utf8')

# A self contained dashboard: embedded data, no external dependencies or requests.
htmltext='''<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>BranchFlow kết quả QA của Khang</title><style>
*{box-sizing:border-box}body{margin:0;background:#f3f6fa;color:#172c38;font:15px system-ui,sans-serif}main{max-width:1280px;margin:auto;padding:36px 24px}h1{font-size:32px;margin:8px 0}h2{font-size:19px}small,.muted{color:#526675}.eyebrow{letter-spacing:2px;font-size:12px;font-weight:700;color:#087f79}.note{padding:18px 22px;background:#fff4d9;border-left:4px solid #d7a340;border-radius:8px;margin:20px 0;line-height:1.65}.cards{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}.card,section{background:white;border:1px solid #dbe4ec;border-radius:12px;padding:20px}.card strong{font-size:34px;display:block;margin:8px 0}.good{color:#087f60}.grid{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:20px 0}.barline{display:grid;grid-template-columns:115px 1fr 34px;gap:12px;align-items:center;margin:12px 0}.bar{background:#e8eff1;height:12px;border-radius:8px;overflow:hidden}.bar i{display:block;height:100%;background:#128781;border-radius:8px}.controls{display:flex;gap:10px;flex-wrap:wrap;margin:16px 0}input,select,button{font:inherit;padding:10px 12px;border:1px solid #b8c8d2;border-radius:7px;background:white}input{flex:1;min-width:200px}button{background:#173d4a;color:white;cursor:pointer}.scroll{overflow:auto;max-height:580px}table{border-collapse:collapse;width:100%;font-size:13px}th,td{text-align:left;padding:12px;border-bottom:1px solid #e1e8ed;vertical-align:top}th{background:#edf4f6;position:sticky;top:0}code{font-size:12px;overflow-wrap:anywhere}.badge{padding:3px 7px;border-radius:5px;background:#e3f4ee;color:#076744;white-space:nowrap}.fail{background:#ffe5e5;color:#942323}a{color:#096b79}.limits li{margin:10px 0;line-height:1.5}footer{line-height:1.7;margin-top:22px}details{margin:14px 0}summary{cursor:pointer;font-weight:600}@media(max-width:750px){main{padding:20px 14px}.cards{grid-template-columns:repeat(2,1fr)}.grid{grid-template-columns:1fr}h1{font-size:25px}}
</style><main><div class="eyebrow">NHÓM 7 · SQA / QC · BÁ THÀNH CHÍ KHANG</div><h1>Kết quả kiểm tra BranchFlow</h1><p class="muted">Azure demo · Ngày 22/11/2026 · HTTP/API và form Web trả HTML</p><div class="note"><b>Phạm vi kết luận:</b> 108 phép kiểm kỹ thuật theo kết quả cuối cùng, gồm 96 HTTP/API và 12 Web HTTP. Đây chưa phải bộ test case T05 được duyệt hoặc nghiệm thu toàn hệ thống. SHA deploy hiện tại chưa xác nhận.</div><div class="cards"><div class="card">Phép kiểm kỹ thuật<strong id="total"></strong><small>Đếm một lần mỗi ID</small></div><div class="card">Kết quả cuối đạt<strong class="good" id="pass"></strong><small id="rate"></small></div><div class="card">Lỗi nghiệp vụ xác nhận<strong>0</strong><small>Trong mẫu này, còn giới hạn</small></div><div class="card">Cần retest<strong>1</strong><small>KH-085 → RT-002, đã đạt</small></div></div><div class="grid"><section><h2>Phân bố phép kiểm</h2><div id="bars"></div><small>Số phép kiểm theo nhóm, không phải độ phủ yêu cầu</small></section><section><h2>Đơn thử đã xử lý</h2><p><b>BF-DEMO-01-20261122-0001</b> · ID 369</p><p>1 ly 30.000 đồng → sửa 2 ly 60.000 đồng → <b class="good">CANCELLED</b></p><p>Giữ lịch sử sửa và hủy; doanh thu sau hủy về mức trước lượt thử. Không thay đổi tồn kho, tài khoản hoặc catalog.</p><details><summary>Phân biệt các lần chạy</summary><p>Bộ chính: 95 đạt lần đầu, 1 không nhận phản hồi. RT-002 xác minh KH-085 trả 409. Lượt chuẩn bị gặp timeout và 429 được lưu riêng, không cộng vào 108. Ba bước lập phiên, retest và logout RT không cộng thêm vào mẫu số.</p></details><small>Thời điểm chốt <span id="stamp"></span></small></section></div><section><h2>Tra cứu kết quả có nguồn</h2><div class="controls"><input id="search" placeholder="Tìm ID, tên kiểm tra hoặc kết quả"><select id="group"><option value="">Mọi nhóm</option></select><select id="role"><option value="">Mọi vai trò</option></select><select id="result"><option value="">Mọi kết quả</option><option>PASS</option><option>FAIL</option><option>BLOCKED</option></select><button id="csv">Tải CSV đang lọc</button></div><p id="shown" class="muted"></p><div class="scroll"><table><thead><tr><th>ID</th><th>Nhóm và kiểm tra</th><th>Vai trò</th><th>Kỳ vọng</th><th>Thực tế</th><th>Kết quả</th></tr></thead><tbody id="rows"></tbody></table></div></section><div class="grid"><section><h2>Phần chưa thực hiện hoặc chưa chốt</h2><ul class="limits"><li>UI tương tác và responsive trên trình duyệt; thiết bị thật và tải.</li><li>Nhập/xuất kho ghi dữ liệu trên fixture riêng; restore drill.</li><li>Chốt T01, SHA deploy và tích hợp T05/T07/T09 chính thức.</li><li>Phiên Walkthrough thực tế và quyết định nhóm cho 9 quan sát.</li></ul></section><section><h2>Nguồn và quy tắc</h2><p>JSON và CSV nằm trong thư mục <code>evidence/2026-11-22</code>. Bản ghi gốc luôn được giữ; kết quả hiệu lực tham chiếu retest cụ thể.</p><p>Tỷ lệ đạt = Pass / (Pass + Fail). Khi chưa có mẫu số hợp lệ thì không tính. Không cộng sự cố môi trường hoặc quan sát đọc mã vào lỗi sản phẩm.</p><p><a href="evidence/2026-11-22/effective-results.csv">CSV nguồn</a> · <a href="evidence/2026-11-22/results.json">Nhật ký gốc</a> · <a href="evidence/2026-11-22/retest-and-web.json">Retest và Web</a></p></section></div><footer><b>Giới hạn:</b> đọc HTTP không xác minh bố cục hoặc thao tác Blazor; không suy kết quả mẫu thành chất lượng toàn hệ thống.<br>Tham chiếu source main <code id="sha"></code>. Tệp mở cục bộ và không gửi dữ liệu ra ngoài.</footer></main><script id="data" type="application/json">DATA_PLACEHOLDER</script><script>
const d=JSON.parse(document.getElementById('data').textContent),el=id=>document.getElementById(id),esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));el('total').textContent=d.results.length;el('pass').textContent=d.summary.PASS||0;el('rate').textContent='Mẫu kỹ thuật đã thực thi; không đo toàn hệ thống';el('stamp').textContent=d.checkedAt;el('sha').textContent=d.sourceReferenceSha;
for(const [name,n] of Object.entries(d.groups)){const x=document.createElement('div');x.className='barline';x.innerHTML='<span>'+esc(name)+'</span><div class="bar"><i style="width:'+100*n/Math.max(...Object.values(d.groups))+'%"></i></div><b>'+n+'</b>';el('bars').append(x)}
for(const [id,key] of [['group','group'],['role','role']])for(const v of [...new Set(d.results.map(x=>x[key]))].sort()){const o=document.createElement('option');o.value=v;o.textContent=v;el(id).append(o)}
let selected=[];function render(){const q=el('search').value.toLowerCase();selected=d.results.filter(r=>(!el('group').value||r.group===el('group').value)&&(!el('role').value||r.role===el('role').value)&&(!el('result').value||r.result===el('result').value)&&JSON.stringify(r).toLowerCase().includes(q));el('shown').textContent=selected.length+' / '+d.results.length+' phép kiểm';el('rows').innerHTML=selected.map(r=>'<tr><td><code>'+esc(r.id)+'</code></td><td><b>'+esc(r.group)+'</b><br>'+esc(r.name)+(r.retestEvidence?'<br><small>Retest: '+esc(r.retestEvidence)+'</small>':'')+'</td><td>'+esc(r.role)+'</td><td>'+esc(r.expected)+'</td><td>'+esc(r.actual)+'</td><td><span class="badge '+(r.result==='PASS'?'':'fail')+'">'+esc(r.result)+'</span></td></tr>').join('')}
for(const id of ['search','group','role','result'])el(id).addEventListener('input',render);el('csv').onclick=()=>{const f=['id','group','name','role','expected','actual','result'];const safe=v=>{let s=String(v??'');if(/^[=+@-]/.test(s))s="'"+s;return '"'+s.replace(/"/g,'""')+'"'};const data='\\ufeff'+[f,...selected.map(r=>f.map(k=>r[k]))].map(a=>a.map(safe).join(',')).join('\\r\\n');const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([data],{type:'text/csv;charset=utf-8'}));a.download='BranchFlow-khang-filter.csv';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)};render();
</script></html>'''
htmltext=htmltext.replace(r"const data='\\ufeff'+", 'const data=String.fromCharCode(65279)+').replace(r".join('\\r\\n')", '.join(String.fromCharCode(13,10))')
htmltext=htmltext.replace('DATA_PLACEHOLDER',json.dumps(canonical,ensure_ascii=False).replace('</','<\\/'))
(ROOT/'dashboard.html').write_text(htmltext,encoding='utf8')
readme='# Bộ bàn giao SQA QC của Khang\n\nNgày 22/11/2026. Nhánh ba-thanh-chi-khang.\n\n'+mdtext(handoff[2:])+ '\n\n## Mở sản phẩm\n\nMở dashboard.html trực tiếp bằng trình duyệt. Tài liệu DOCX và bản Markdown ở documents. Hồ sơ BT07 ở bai-tap/walkthrough/khang. Dữ liệu nguồn ở evidence/2026-11-22; không chứa mật khẩu hoặc token.\n\n## Lặp lại kiểm tra\n\nRunner check_public.py cần biến môi trường BRANCHFLOW_DEMO_PASSWORD. Runner tạo một đơn giả lập và hủy đúng đơn đó; đọc hướng dẫn T06 và xác nhận môi trường trước khi chạy. Không chạy seed/reset public. Bộ nguyên bản và retest được giữ riêng.\n'
(ROOT/'README.md').write_text(readme,encoding='utf8')
print(json.dumps({'effectiveChecks':len(effective),'counts':dict(counts),'groups':dict(groups),'documents':len(list(OUTPUT.glob('*.docx')))+len(list(BT.glob('*.docx')))},ensure_ascii=False))
