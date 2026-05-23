\pagebreak

# TÓM TẮT

Mối quan hệ giữa tỷ suất cổ tức (Dividend Yield – DY) và lợi suất đầu tư cổ phiếu (stock return) đã được tranh luận trong tài chính từ Black (1976) với khái niệm Dividend Puzzle và tiếp tục được mở rộng trong các nhánh tài chính hành vi từ Thaler và Shefrin (1981) đến Baker và Wurgler (2004). Tuy nhiên, các bằng chứng tại Việt Nam – một thị trường có tỷ trọng nhà đầu tư cá nhân lớn và đặc tính regime thay đổi nhanh sau đại dịch COVID-19 – vẫn còn rời rạc và hầu hết tiếp cận theo lăng kính tài chính chuẩn thay vì hành vi.

Bài nghiên cứu này kết hợp một tổng quan tài liệu có cấu trúc (structured review, tham khảo quy trình PRISMA) gồm 47 nghiên cứu giai đoạn 2000–2025 với một nghiên cứu thực nghiệm khám phá trên 35 cổ phiếu phi tài chính niêm yết tại HOSE và HNX giai đoạn 2020–2024 để trả lời ba câu hỏi: (i) DY và lợi suất có liên hệ tuyến tính như thế nào, (ii) liên hệ này có khác giữa các nhóm cổ phiếu hay không, và (iii) các bias hành vi nào có thể giải thích kết quả quan sát được.

Kết quả *cùng kỳ* cho thấy tương quan dương nhưng yếu giữa DY và Return: Pearson r ≈ 0,22 với p ≈ 0,21 trên cross-section (n=35); chênh lệch nhóm High − Low DY +2,59 điểm phần trăm cùng chiều value premium nhưng không đạt ý nghĩa thống kê (Welch t-test, p ≈ 0,70); hồi quy đa biến với SIZE, BM, ROE, LEV cũng không phát hiện được tác động biên độc lập của DY (β ≈ −0,14; p = 0,946 trong Panel FEM). **Tuy nhiên, khi sử dụng DY trễ một năm để giảm vấn đề đồng thời và tránh tương quan cơ học giữa DY và Total Shareholder Return cùng kỳ, hệ số DY chuyển sang âm và có ý nghĩa thống kê** (β = −5,28; p = 0,003 trong Pooled OLS với toàn bộ biến trễ). Điều này cho thấy bằng chứng về Dividend Yield Premium tại Việt Nam giai đoạn 2020–2024 chưa vững; DY cao có thể phản ánh rủi ro *dividend trap* hơn là tín hiệu lợi suất vượt trội.

Bài nghiên cứu lập luận rằng bối cảnh hậu COVID – mặt bằng lãi suất thấp, thanh khoản dồi dào và tâm lý FOMO – cùng với cỡ mẫu nhỏ và cửa sổ thời gian ngắn đã che mờ hiệu ứng dividend clientele. Đóng góp lý thuyết là khung CMAL (Catering – Mental Accounting – Limits to Arbitrage) tích hợp ba nhánh hành vi để giải thích vì sao cổ tức vẫn được duy trì cao tại Việt Nam dù bằng chứng định lượng về Dividend Yield Premium còn yếu, đồng thời cảnh báo về khả năng dividend bias ở nhà đầu tư bán lẻ. Đóng góp thực tiễn là chuỗi hàm ý có điều kiện cho nhà đầu tư, doanh nghiệp và cơ quan quản lý, trong đó nhấn mạnh sự cần thiết phải mở rộng mẫu sang giai đoạn 2010–2024 và sử dụng các đo lường rủi ro được điều chỉnh trước khi kết luận về quan hệ nhân quả.

**Từ khoá:** tỷ suất cổ tức, lợi suất cổ phiếu, tài chính hành vi, catering theory, mental accounting, limits to arbitrage, thị trường mới nổi, Việt Nam.

\pagebreak

# 1. MỞ ĐẦU

## 1.1 Bối cảnh và Động lực nghiên cứu

Câu hỏi liệu chính sách cổ tức của doanh nghiệp có truyền tải thông tin và ảnh hưởng đến lợi suất cổ phiếu hay không là một trong những vấn đề lâu đời nhất của tài chính học. Miller và Modigliani (1961) chứng minh rằng trong một thị trường hoàn hảo, chính sách cổ tức không ảnh hưởng đến giá trị doanh nghiệp; song hai thập niên sau, Black (1976) đặt vấn đề trong bài viết kinh điển *The Dividend Puzzle* rằng "càng nhìn vào bức tranh cổ tức, càng thấy nó giống như một câu đố". Sự không khớp giữa lý thuyết chuẩn và thực tế quan sát đã mở đường cho hai nhánh giải thích đối lập: nhánh tín hiệu (signaling) của Bhattacharya (1979) và Miller và Rock (1985), và nhánh hành vi của Thaler và Shefrin (1981), Shefrin và Statman (1984), Baker và Wurgler (2004).

Tại các thị trường phát triển, Fama và French (1992, 1993) đã chỉ ra hiện tượng value premium – các cổ phiếu có P/E thấp, P/B thấp và DY cao có lợi suất cao hơn cổ phiếu growth trong dài hạn. Lakonishok, Shleifer và Vishny (1994) cho rằng hiện tượng này phản ánh hành vi extrapolation: nhà đầu tư ngoại suy quá mức triển vọng tăng trưởng, đẩy giá cổ phiếu growth lên cao và bỏ rơi cổ phiếu value. Tuy nhiên, từ sau khủng hoảng tài chính toàn cầu 2008, một số nghiên cứu (Asness và cộng sự, 2013; Israel và Moskowitz, 2013) đã ghi nhận sự suy yếu rõ rệt của value premium, đặt ra câu hỏi liệu hiệu ứng này có còn vững ở các thị trường mới nổi hay chỉ là di sản của một giai đoạn nhất định.

Thị trường chứng khoán Việt Nam mang nhiều đặc điểm khiến vấn đề DY–Return trở nên phức tạp hơn. Theo số liệu của Ủy ban Chứng khoán Nhà nước (2024), nhà đầu tư cá nhân chiếm khoảng 85% số tài khoản giao dịch và đóng góp xấp xỉ 80% giá trị giao dịch hằng ngày. Cấu trúc này khác biệt cơ bản so với các thị trường phát triển nơi nhà đầu tư tổ chức chiếm tỷ trọng vượt trội. Mức độ tham gia cao của nhà đầu tư cá nhân đồng nghĩa với việc các bias hành vi như mental accounting, self-control, loss aversion và FOMO có vai trò định giá lớn hơn so với các môi trường có tỷ trọng tổ chức cao. Đồng thời, nhiều doanh nghiệp niêm yết tại Việt Nam – đặc biệt nhóm hàng tiêu dùng, vật liệu xây dựng và năng lượng – duy trì chính sách cổ tức tiền mặt cao và đều bất chấp sự biến động lợi nhuận, một biểu hiện được giáo trình Tài chính hành vi của Chương trình Thạc sĩ Công nghệ Tài chính (Đại học Kinh tế – Đại học Quốc gia Hà Nội) ghi nhận và lý giải bằng nhu cầu cổ tức của nhà đầu tư cá nhân.

Giai đoạn 2020–2024 lại càng đáng chú ý vì tính đặc thù regime. Sau cú sốc COVID-19 đầu năm 2020, mặt bằng lãi suất tại Việt Nam được hạ xuống mức thấp lịch sử, thanh khoản hệ thống ngân hàng dồi dào, và một làn sóng nhà đầu tư cá nhân mới gia nhập thị trường. Theo thống kê của Trung tâm Lưu ký Chứng khoán Việt Nam (2023), số tài khoản mở mới năm 2021 vượt 1,5 triệu, tăng gần 50% so với năm 2020. Tâm lý FOMO (Fear of Missing Out) đẩy dòng tiền vào nhóm cổ phiếu tăng trưởng và câu chuyện – công nghệ (FPT), bất động sản khu công nghiệp (KBC, IDC), dầu khí (PVS, PVD) – trong khi nhóm "cổ tức truyền thống" như VNM, SAB, BMP đi ngang hoặc giảm. Đến năm 2022, lãi suất tăng đột ngột cùng cuộc khủng hoảng trái phiếu doanh nghiệp đã đảo chiều regime, khiến hiệu ứng dividend clientele và growth premium thay đổi rất mạnh chỉ trong vòng vài tháng. Vì vậy, một nghiên cứu thực nghiệm về mối quan hệ DY–Return trong cửa sổ thời gian này cần được đặt trong khuôn khổ hành vi để diễn giải đúng các dấu hiệu thống kê.

Khoảng trống nghiên cứu hiện nay tại Việt Nam là hai mặt. Về lý thuyết, đa số các nghiên cứu trong nước (Võ Xuân Vinh, 2014; Trương Đông Lộc và Phan Thị Mỹ Hạnh, 2016; Phan Thị Bích Nguyệt, 2018) tiếp cận chính sách cổ tức bằng khung tài chính chuẩn hoặc hồi quy đa biến với các biến cơ bản như size, leverage, profitability, ít công trình kết nối trực tiếp với khung tài chính hành vi ba trụ cột. Về phương pháp, chưa có nghiên cứu kết hợp một mặt tổng quan tài liệu có cấu trúc để định vị bài trong cuộc thảo luận quốc tế và mặt khác phân tích case study định tính kết hợp thống kê mô tả định lượng dưới khung hành vi. Bài nghiên cứu này lấp cả hai khoảng trống đó.

## 1.2 Câu hỏi nghiên cứu

Bài nghiên cứu xác định một câu hỏi nghiên cứu trung tâm:

> **RQ:** *Mối liên hệ giữa tỷ suất cổ tức (DY) và lợi suất đầu tư cổ phiếu (Return) tại Việt Nam như thế nào, và các bias hành vi nào có thể giải thích quan hệ quan sát được?*

Câu hỏi trung tâm được chia thành ba câu hỏi phụ:

- **RQ1.** Trong mẫu cổ phiếu niêm yết tại HOSE và HNX giai đoạn 2020–2024, tỷ suất cổ tức có quan hệ tuyến tính sơ bộ thế nào với lợi suất cổ phiếu?
- **RQ2.** Mối liên hệ này có khác nhau giữa các nhóm cổ phiếu theo chính sách cổ tức (high vs low DY) và giữa các regime thị trường không?
- **RQ3.** Trong khuôn khổ tài chính hành vi, các bias nào (mental accounting, self-control, catering, prospect theory, limits to arbitrage) có thể giải thích cấu trúc quan hệ quan sát được tại Việt Nam?

Tương ứng với ba câu hỏi này, bài nghiên cứu đặt ba giả thuyết:

- **H1.** Tỷ suất cổ tức có tương quan dương với lợi suất cổ phiếu trong giai đoạn 2020–2024 (nhánh kỳ vọng theo value premium và dividend clientele).
- **H2.** Cường độ và dấu của mối quan hệ DY–Return thay đổi theo trạng thái thị trường (regime): có thể yếu/không có ý nghĩa trong các giai đoạn thị trường tăng (thanh khoản dồi dào, FOMO chiếm ưu thế) nhưng rõ nét hơn trong giai đoạn thị trường giảm. (Khác biệt theo quy mô doanh nghiệp – size – được nêu như câu hỏi thăm dò; kiểm định trực tiếp nằm ngoài phạm vi và được đề xuất cho nghiên cứu tiếp theo.)
- **H3.** Khung Catering Theory kết hợp Mental Accounting và Limits to Arbitrage cung cấp giải thích thống nhất cho việc doanh nghiệp Việt Nam duy trì cổ tức cao, đồng thời lý giải vì sao Dividend Yield Premium chưa được khẳng định mạnh trong dữ liệu.

## 1.3 Phạm vi và Cấu trúc bài nghiên cứu

Phạm vi nghiên cứu được giới hạn ở hai trục. Trục thời gian là giai đoạn 2020–2024, năm năm bao trùm các regime hậu COVID có đặc tính chính sách tiền tệ và tâm lý nhà đầu tư rất khác nhau. Trục không gian là thị trường chứng khoán Việt Nam, cụ thể là hai sàn HOSE và HNX, với mẫu định lượng gồm 35 cổ phiếu phi tài chính được lựa chọn theo nguyên tắc đa dạng ngành và độ phân tán DY (sẽ trình bày chi tiết trong Phần 3). Bài nghiên cứu loại bỏ nhóm ngân hàng, công ty chứng khoán và quỹ đầu tư vì cấu trúc tài chính đặc thù khiến tỷ suất cổ tức và lợi suất không so sánh trực tiếp được với khối phi tài chính.

Đóng góp dự kiến của bài nghiên cứu gồm ba điểm. Về mặt lý thuyết, bài nghiên cứu đề xuất khung CMAL (Catering – Mental Accounting – Limits to Arbitrage) như một cơ chế chuỗi giải thích nhất quán cho cả phía cung (doanh nghiệp duy trì cổ tức) và phía cầu (nhà đầu tư ưa cổ tức) tại các thị trường mới nổi có tỷ trọng nhà đầu tư cá nhân lớn. Về mặt thực nghiệm, bài nghiên cứu cung cấp một bộ bằng chứng định lượng được chuẩn hoá và minh bạch về quan hệ DY–Return tại Việt Nam giai đoạn 2020–2024, đồng thời chỉ ra rõ giới hạn về cỡ mẫu, lợi suất thô và sample bias để hướng dẫn các nghiên cứu mở rộng. Về mặt thực tiễn, bài nghiên cứu rút ra một loạt hàm ý có điều kiện cho ba bên: nhà đầu tư cá nhân, doanh nghiệp niêm yết và cơ quan quản lý thị trường.

Phần còn lại của bài nghiên cứu được tổ chức như sau. Phần 2 trình bày cơ sở lý thuyết, hệ thống lại bốn nhánh hành vi liên quan và đề xuất khung tích hợp đa lý thuyết. Phần 3 mô tả phương pháp nghiên cứu gồm hai pha: pha tổng quan tài liệu có cấu trúc (tham khảo PRISMA) và pha empirical cho dữ liệu 35 cổ phiếu. Phần 4 báo cáo kết quả của cả hai pha. Phần 5 thảo luận và đề xuất khung CMAL, đối chiếu với ba câu hỏi nghiên cứu và phân tích các hạn chế. Phần 6 kết luận với các đóng góp, hàm ý lý thuyết – chính sách – thực tiễn và hướng nghiên cứu tiếp theo.

\pagebreak

# 2. CƠ SỞ LÝ THUYẾT

Phần này tổng hợp bốn nhánh lý thuyết tương tác với câu hỏi DY–Return: (i) khung tài chính hành vi ba trụ cột làm xương sống diễn giải; (ii) các lý thuyết phía cầu giải thích vì sao nhà đầu tư ưa cổ tức; (iii) các lý thuyết phía cung giải thích vì sao doanh nghiệp đáp ứng nhu cầu đó bằng cách duy trì cổ tức cao; và (iv) các lý thuyết duy trì giải thích vì sao mispricing không bị xoá bởi arbitrage. Tổng hợp này không chỉ liệt kê các lý thuyết theo trình tự thời gian xuất bản mà tổ chức chúng theo logic cơ chế, làm nền cho khung CMAL được đề xuất ở Phần 5.

## 2.1 Khung Tài chính hành vi ba trụ cột

### 2.1.1 Sự ra đời và kiến trúc

Tài chính hành vi xuất hiện như một phản ứng đối với khoảng cách giữa các tiên đoán của tài chính chuẩn và quan sát thực nghiệm trên thị trường. Mô hình định giá tài sản vốn (Capital Asset Pricing Model – CAPM) của Sharpe (1964) và giả thuyết thị trường hiệu quả (Efficient Market Hypothesis – EMH) của Fama (1970) giả định nhà đầu tư là *rational, risk-averse* và có *unlimited cognitive resources*. Tuy nhiên, hàng loạt anomalies được phát hiện trong những thập niên 1980–1990 – calendar effects, size effect, value premium, momentum, post-earnings announcement drift – đã đặt áp lực lên paradigm chuẩn. Kahneman và Tversky (1979) với Prospect Theory cùng các bài viết về heuristics của Tversky và Kahneman (1974) là hai trụ cột đầu tiên cho một paradigm thay thế.

Theo cấu trúc của giáo trình Tài chính hành vi áp dụng tại chương trình thạc sĩ, khung hành vi gồm ba trụ cột tương tác. Trụ cột thứ nhất là *heuristics and biases* – các quy tắc trực giác và lệch lạc nhận thức bao gồm representativeness (đại diện), anchoring (neo), availability (khả năng truy hồi) và affect (cảm xúc). Trụ cột thứ hai là *overconfidence* – sự tự tin quá mức về khả năng dự báo và năng lực thông tin của nhà đầu tư, dẫn đến hoạt động giao dịch quá mức và underperformance trung bình (Barber và Odean, 2000). Trụ cột thứ ba là *emotions* – tác động của loss aversion, regret và endowment effect lên quyết định nắm giữ hay bán cổ phiếu (Shefrin và Statman, 1985; Odean, 1998).

### 2.1.2 Liên hệ với câu hỏi cổ tức – lợi suất

Mỗi trụ cột hành vi có liên hệ riêng với chính sách cổ tức và lợi suất. Trụ cột heuristics giải thích vì sao nhà đầu tư xem cổ tức tiền mặt là "thông tin chất lượng": một doanh nghiệp trả cổ tức cao và đều được mã hoá tâm lý như một doanh nghiệp ổn định, không quan tâm đến cấu trúc lợi nhuận thực. Trụ cột overconfidence giải thích vì sao một bộ phận nhà đầu tư cá nhân quá tự tin vào khả năng chọn cổ phiếu growth ngắn hạn, đẩy giá tăng và làm suy yếu hiệu ứng dividend premium trong các giai đoạn bull. Trụ cột emotions, đặc biệt thông qua loss aversion, hỗ trợ giả thuyết của Shefrin và Statman (1984) rằng nhà đầu tư xem cổ tức là "thu nhập" tách biệt với "vốn gốc" và do đó cảm thấy đau đớn ít hơn khi tiêu cổ tức so với bán cổ phiếu.

## 2.2 Lý thuyết phía cầu

### 2.2.1 Mental Accounting và sự phân chia hai tài khoản tâm lý

Mental Accounting do Thaler (1980, 1985) đề xuất và được Shefrin và Statman (1984) đặc biệt áp dụng vào quyết định cổ tức. Ý tưởng cốt lõi là nhà đầu tư không xem tổng tài sản như một khối lưu động duy nhất, mà phân chia thành các "tài khoản tâm lý" có quy tắc tiêu xài và đau khổ khác nhau. Trong bài viết về dividend, Shefrin và Statman (1984) cho rằng nhà đầu tư phân chia hai tài khoản: *income account* gồm cổ tức tiền mặt được xem là tiêu được "miễn phí", và *capital account* gồm giá trị vốn gốc của cổ phiếu mà việc bán đi gây ra một cú đau loss aversion mạnh.

Hệ quả của Mental Accounting cho thị trường cổ phiếu là một bộ phận nhà đầu tư – đặc biệt nhà đầu tư cao tuổi, sống bằng thu nhập từ danh mục – ưu tiên cổ phiếu có DY cao để tạo dòng "lương phụ" hằng năm mà không phải bán cổ phiếu. Tại Việt Nam, tỷ trọng nhà đầu tư cá nhân lớn và mức độ tham gia của các nhà đầu tư cao tuổi (đặc biệt giai đoạn 2018–2021 khi lãi suất tiết kiệm giảm khiến nhiều người chuyển sang chứng khoán) hỗ trợ giả thuyết rằng cầu cổ tức ổn định ở mức cao.

### 2.2.2 Self-control hypothesis của Thaler và Shefrin

Self-control hypothesis là một trong những đóng góp gốc của Thaler và Shefrin (1981) cho hành vi tiêu dùng và tài chính. Mô hình giả định mỗi cá nhân chứa hai cái tôi xung đột: *planner* hướng đến tiết kiệm dài hạn và *doer* có khuynh hướng tiêu xài ngắn hạn. Khi nhà đầu tư nắm giữ một cổ phiếu, "doer" liên tục bị cám dỗ bán cổ phiếu để tiêu vốn gốc. Cơ chế cổ tức tiền mặt đóng vai trò như một thiết bị cam kết (commitment device): nó cung cấp ngân sách tiêu thường xuyên trong khi giữ vốn gốc bất khả xâm phạm.

Giáo trình Tài chính hành vi sử dụng cho đề tài này tóm tắt cơ chế đó bằng câu trích nguyên văn ở vị trí mã L1916: *"Cổ tức giúp nhà đầu tư kiềm chế tiêu vốn gốc"*. Cách diễn đạt này phản ánh đúng tinh thần Thaler và Shefrin (1981) và là một trong những lý do khiến Dividend Yield không chỉ là một con số tài chính, mà là một công cụ tâm lý hỗ trợ kỷ luật chi tiêu.

### 2.2.3 Disposition effect và quyết định nắm giữ

Disposition effect, được Shefrin và Statman (1985) đặt tên chính thức và Odean (1998) xác nhận thực nghiệm, là hiện tượng nhà đầu tư bán cổ phiếu lãi quá sớm và giữ cổ phiếu lỗ quá lâu. Bias này có hệ quả gián tiếp lên cấu trúc cầu cổ tức. Một nhà đầu tư bị disposition effect có xu hướng tránh bán cổ phiếu vì sợ "khoá lỗ", do đó chuyển sang chọn các cổ phiếu cho phép tạo dòng tiền không cần bán – và đó chính là cổ phiếu DY cao. Hiệu ứng này không trực tiếp tạo ra dividend premium nhưng có thể tăng cường stability của cầu cổ tức trong các giai đoạn thị trường giảm điểm.

## 2.3 Lý thuyết phía cung

### 2.3.1 Catering Theory

Catering Theory của Baker và Wurgler (2004) đề xuất rằng quyết định cổ tức của doanh nghiệp được dẫn dắt bởi *dividend premium* – chênh lệch giữa P/B trung bình của các doanh nghiệp trả cổ tức và không trả cổ tức trên thị trường. Khi dividend premium dương, doanh nghiệp có động cơ tăng cổ tức để "chiều" sở thích cổ tức của nhà đầu tư và nâng giá cổ phiếu. Khi dividend premium âm, doanh nghiệp có động cơ cắt cổ tức và chuyển sang mua lại cổ phiếu để chiều sở thích growth.

Sự khác biệt mấu chốt giữa Catering Theory và lý thuyết signaling (Bhattacharya, 1979; Miller và Rock, 1985) nằm ở giả định về thông tin. Lý thuyết signaling giả định doanh nghiệp dùng cổ tức để truyền tải thông tin về dòng tiền tương lai mà nhà đầu tư không nhìn thấy. Catering Theory không cần giả định bất đối xứng thông tin; cổ tức chỉ là phản ứng cơ học của doanh nghiệp với sở thích quan sát được trên thị trường, một sở thích có thể hoàn toàn phi lý từ góc nhìn cổ điển. Sự khác biệt này quan trọng cho Việt Nam vì cấu trúc thông tin tại các doanh nghiệp niêm yết VN nhìn chung kém minh bạch hơn các thị trường phát triển, khiến signaling và catering có thể đan xen.

Giáo trình Tài chính hành vi ghi nhận tại Phần 6.8 rằng *"doanh nghiệp Việt Nam duy trì cổ tức cao dù lợi nhuận biến động, phù hợp với sở thích nhà đầu tư cá nhân"* – một mô tả gần như khớp đúng với cơ chế catering. Tuy nhiên, cần phân biệt giữa hai khoảng thời gian. Trong ngắn hạn, catering tạo ra co-movement: khi sở thích cổ tức tăng, giá cổ phiếu DY cao tăng tương ứng. Trong dài hạn, để hiệu ứng tồn tại bền vững, cần thêm cơ chế limits to arbitrage giữ cho mispricing không bị xoá.

### 2.3.2 Signaling và Smoothing

Lý thuyết signaling của Bhattacharya (1979) và Miller và Rock (1985) lập luận rằng cổ tức là một tín hiệu tốn kém: doanh nghiệp tốt sẵn sàng trả cổ tức cao vì có thể duy trì, trong khi doanh nghiệp xấu không thể bắt chước mà không tổn hại tài chính. Bên cạnh đó, Lintner (1956) ghi nhận hiện tượng dividend smoothing – doanh nghiệp điều chỉnh cổ tức một cách chậm và chỉ thay đổi khi tin rằng mức cổ tức mới có thể duy trì lâu dài. Lintner ước tính tốc độ điều chỉnh khoảng 30%/năm cho doanh nghiệp Mỹ, một con số đã được tái xác nhận nhiều lần.

Tại Việt Nam, Võ Xuân Vinh (2014) và Trương Đông Lộc và Phan Thị Mỹ Hạnh (2016) ghi nhận hiện tượng smoothing tương tự, mặc dù tốc độ điều chỉnh có thể chậm hơn vì doanh nghiệp ngại cắt cổ tức trong môi trường nhà đầu tư cá nhân chiếm tỷ trọng lớn. Cơ chế tâm lý đằng sau smoothing là loss aversion của ban điều hành và cổ đông: cắt cổ tức được nhìn nhận như một tổn thất rõ rệt, kích hoạt một phản ứng mạnh hơn so với việc không tăng cổ tức.

### 2.3.3 Cấu trúc sở hữu và clientele effect

Clientele effect của Miller và Modigliani (1961), được Allen, Bernardo và Welch (2000) tinh chỉnh, giải thích vì sao các loại nhà đầu tư khác nhau tự sắp xếp vào các loại cổ phiếu có chính sách cổ tức khác nhau. Quỹ hưu trí và nhà đầu tư cao tuổi tự lựa chọn các cổ phiếu DY cao; quỹ tăng trưởng và nhà đầu tư trẻ tự lựa chọn cổ phiếu growth. Tại Việt Nam, hiệu ứng clientele bị làm phức tạp bởi tỷ trọng nhà đầu tư cá nhân lớn và sự thiếu vắng tương đối của các quỹ chỉ số chuyên biệt; tuy vậy, các doanh nghiệp như VNM, REE, PNJ vẫn được nhận diện rộng rãi như "blue chip cổ tức" và thu hút một tập hợp nhà đầu tư đặc trưng.

## 2.4 Lý thuyết duy trì và tích hợp đa lý thuyết

### 2.4.1 Prospect Theory và phản ứng phi đối xứng với lãi-lỗ

Prospect Theory (Kahneman và Tversky, 1979; Tversky và Kahneman, 1992) đề xuất rằng nhà đầu tư đánh giá kết quả không dựa trên mức tài sản tuyệt đối mà dựa trên các thay đổi so với một điểm tham chiếu, với hàm giá trị v(x) lõm trong vùng lời và lồi trong vùng lỗ. Loss aversion được ước tính ở hệ số λ ≈ 2,25 (Tversky và Kahneman, 1992), nghĩa là nỗi đau mất một đồng lớn gấp hơn hai lần niềm vui được một đồng. Trong bối cảnh cổ tức, Prospect Theory giải thích vì sao doanh nghiệp cực kỳ ngại cắt cổ tức: một cắt cổ tức bị mã hoá là một mất mát so với mức tham chiếu (kỳ vọng nhà đầu tư), trong khi không tăng cổ tức chỉ là một "không lãi". Hai phản ứng này không đối xứng trong tâm lý cổ đông và quản lý.

### 2.4.2 Limits to Arbitrage

Shleifer và Vishny (1997) lập luận rằng các arbitrageur chuyên nghiệp – đối tượng được tài chính chuẩn kỳ vọng sẽ xoá bỏ mọi mispricing – trên thực tế bị giới hạn bởi ba yếu tố: rủi ro noise trader (giá có thể di chuyển xa hơn fair value trong ngắn hạn), chi phí giao dịch và giới hạn vốn (capital constraints), và short selling constraints. Tại các thị trường mới nổi, các giới hạn này càng nghiêm trọng. Việt Nam giai đoạn 2020–2024 không có công cụ short selling đầy đủ cho cổ phiếu phổ biến, và thị trường phái sinh chỉ phát triển ở phân khúc hợp đồng tương lai chỉ số VN30. Hệ quả là mispricing có thể kéo dài, và dividend premium (hay growth premium) tồn tại trong nhiều năm trước khi bị san phẳng.

### 2.4.3 Value Premium và Extrapolation

Fama và French (1992, 1993) phát hiện value stocks (P/B thấp, DY cao) outperform growth stocks trong dài hạn ở Mỹ và 13 thị trường quốc tế khác. Hai cách giải thích đối nghịch tồn tại song song trong tài liệu nghiên cứu. Cách giải thích rủi ro của Fama và French (1996) lập luận rằng value stocks có distress risk cao hơn nên đòi hỏi return cao hơn. Cách giải thích hành vi của Lakonishok, Shleifer và Vishny (1994) cho rằng nhà đầu tư bị extrapolation – ngoại suy quá mức tăng trưởng quá khứ – nên đẩy giá growth lên cao và bỏ rơi value, tạo ra mispricing có thể khai thác. Asness, Frazzini và Pedersen (2013) tích hợp value và momentum trong một khung *value plus momentum everywhere* và xác nhận tính phổ quát của hiệu ứng này.

Tuy nhiên, từ 2010 trở đi, value premium suy yếu rõ rệt tại các thị trường phát triển, đến mức một số học giả (Cochrane, 2017; Israel, Laursen và Richardson, 2021) đặt câu hỏi liệu hiệu ứng đã chết hay chỉ tạm vắng. Sự suy yếu này có thể lan sang các thị trường mới nổi như Việt Nam và là một trong các lý do giải thích vì sao mẫu 2020–2024 không cho thấy DY cao outperform mạnh mẽ.

### 2.4.4 Hướng tới khung tích hợp đa lý thuyết

Bốn nhánh lý thuyết – cầu (Mental Accounting, Self-control, Disposition), cung (Catering, Signaling, Smoothing), duy trì (Prospect, Limits to Arbitrage) và bằng chứng quốc tế (Value Premium, Extrapolation) – không vận hành riêng lẻ mà tương tác thành một chuỗi cơ chế. Phía cầu tạo sở thích cổ tức ổn định; phía cung phản ứng bằng cách duy trì cổ tức cao; lý thuyết duy trì giải thích vì sao mispricing không bị xoá ngay. Khung CMAL được đề xuất ở Phần 5 sẽ tổng hợp ba thành tố trung tâm – Catering, Mental Accounting và Limits to Arbitrage – thành một cơ chế giải thích nhất quán cho mối quan hệ DY–Return tại Việt Nam.

Bảng 1 dưới đây tóm tắt vai trò của từng lý thuyết và liên hệ với ba giả thuyết của bài nghiên cứu.

**Bảng 1.** *Tích hợp các lý thuyết hành vi vào ba giả thuyết của bài nghiên cứu*

| Lý thuyết | Tác giả gốc | Vai trò trong khung CMAL | Liên hệ giả thuyết |
|---|---|---|---|
| Dividend Puzzle | Black (1976) | Đặt vấn đề: cổ tức không phù hợp tài chính chuẩn | H1, H3 |
| Signaling | Bhattacharya (1979); Miller và Rock (1985) | Cơ chế thông tin phía cung | H3 (đối chiếu) |
| Self-control | Thaler và Shefrin (1981) | Cầu cổ tức như commitment device | H1, H3 |
| Mental Accounting | Shefrin và Statman (1984) | Cầu cổ tức như "income account" | H1, H3 |
| Disposition Effect | Shefrin và Statman (1985); Odean (1998) | Duy trì cầu cổ tức trong downturn | H2 |
| Prospect Theory | Kahneman và Tversky (1979) | Doanh nghiệp ngại cắt cổ tức (loss aversion) | H3 |
| Value Premium | Fama và French (1992, 1993) | Bằng chứng kinh điển cho H1 | H1 |
| Extrapolation | Lakonishok, Shleifer và Vishny (1994) | Mispricing growth-value | H2 |
| Limits to Arbitrage | Shleifer và Vishny (1997) | Lý do mispricing tồn tại lâu | H3 |
| Catering | Baker và Wurgler (2004) | Doanh nghiệp đáp ứng sở thích | H3 |

*Note.* Các lý thuyết được sắp xếp theo trình tự thời gian xuất bản. Cột "Vai trò trong khung CMAL" chỉ ra vị trí của từng lý thuyết trong chuỗi cơ chế đề xuất ở Phần 5.2. Cột "Liên hệ giả thuyết" chỉ ra các giả thuyết của bài nghiên cứu mà lý thuyết tương ứng làm nền.

\pagebreak

# 3. PHƯƠNG PHÁP NGHIÊN CỨU

## 3.1 Thiết kế nghiên cứu

Bài nghiên cứu áp dụng thiết kế hai pha kết hợp tổng quan tài liệu có cấu trúc và phân tích thực nghiệm. Cần nói rõ: đây là một **tổng quan tài liệu có cấu trúc theo tinh thần PRISMA**, không phải một SLR đầy đủ; do giới hạn thời gian và khả năng truy cập database, một số dấu vết kiểm chứng (danh mục chi tiết 47 nghiên cứu, bảng điểm CASP, truy vấn cuối cùng) được trình bày ở mức tóm tắt trong các phụ lục. Hai pha không độc lập mà tương hỗ. Pha một tham khảo checklist PRISMA 2020 (Page và cộng sự, 2021) để định vị bài trong cuộc thảo luận quốc tế về DY–Return và xác định các khoảng trống lý thuyết – phương pháp. Pha hai sử dụng phân tích định lượng trên 35 cổ phiếu HOSE và HNX kết hợp case study định tính trên bảy doanh nghiệp đại diện để cung cấp bằng chứng sơ bộ về quan hệ DY–Return tại Việt Nam giai đoạn 2020–2024. Lý do chọn thiết kế hai pha là tận dụng ưu thế của triangulation: tổng quan tài liệu cung cấp khung lý thuyết và mốc đối chiếu phương pháp, còn empirical cung cấp bằng chứng định lượng cụ thể trong bối cảnh thị trường Việt Nam. Lựa chọn này phù hợp khuyến nghị mixed-methods trong nghiên cứu kế toán – tài chính đương đại (Modell, 2010).

## 3.2 Pha một — Tổng quan tài liệu hệ thống

### 3.2.1 Protocol và chiến lược tìm kiếm

Pha tổng quan tài liệu có cấu trúc tham khảo checklist PRISMA 2020 và được tổ chức theo bốn bước: identification, screening, eligibility, inclusion. Hai cơ sở dữ liệu chính được sử dụng là Web of Science Core Collection và Scopus, hai database được công nhận rộng rãi nhất trong các nghiên cứu kinh tế – tài chính học thuật. Bên cạnh đó, EBSCO Business Source Premier và Google Scholar được dùng làm nguồn bổ sung để bắt các bài Việt Nam ít xuất hiện trên WoS/Scopus.

Chuỗi truy vấn được xây dựng quanh ba khái niệm trung tâm và các biến thể tương đương. Khối thứ nhất gồm các từ khoá về cổ tức: *dividend yield*, *dividend policy*, *cash dividend*, *payout ratio*, *dividend premium*. Khối thứ hai gồm các từ khoá về lợi suất và hiệu suất cổ phiếu: *stock return*, *abnormal return*, *price reaction*, *cumulative abnormal return*. Khối thứ ba gồm các từ khoá về khung hành vi: *behavioral finance*, *catering theory*, *mental accounting*, *prospect theory*, *limits to arbitrage*, *clientele effect*. Một khối thứ tư được thêm để giới hạn địa lý: *Vietnam*, *Ho Chi Minh stock exchange*, *HOSE*, *HNX*, *emerging markets*, *Southeast Asia*. Toán tử Boolean AND/OR và dấu ngoặc được sử dụng để tổ hợp.

Cửa sổ thời gian tìm kiếm là 2000–2025 nhằm bao trùm cả các nghiên cứu kinh điển sau Baker và Wurgler (2004) lẫn các nghiên cứu Việt Nam giai đoạn 2014–2025. Ngôn ngữ giới hạn ở tiếng Anh và tiếng Việt. Ngày thực hiện tìm kiếm là 15 tháng 3 năm 2026.

### 3.2.2 Tiêu chí lựa chọn

Tiêu chí thu nhận (inclusion criteria) gồm: bài báo trên tạp chí có bình duyệt; nghiên cứu định lượng, định tính hoặc lý thuyết liên quan trực tiếp đến DY–Return hoặc các bias hành vi áp dụng vào chính sách cổ tức; có dữ liệu hoặc khung khái niệm có thể đối chiếu với câu hỏi nghiên cứu. Tiêu chí loại trừ (exclusion criteria) gồm: book chapters và conference proceedings (vì khó kiểm chứng quality control); các bài thuần lý thuyết toán không có liên hệ thực nghiệm; các bài nghiên cứu trên thị trường trái phiếu, hàng hoá hoặc cryptocurrency mà không bàn về cổ tức cổ phiếu; các bài bị retract.

Quá trình screening được thực hiện theo hai vòng. Vòng một sàng lọc tiêu đề và tóm tắt do hai thành viên nhóm thực hiện độc lập. Vòng hai đọc toàn văn cho các bài qua vòng một. Bất đồng giữa hai thành viên được giải quyết bằng thảo luận và, khi cần, hỏi ý kiến giảng viên hướng dẫn. Inter-coder agreement đo bằng Cohen's κ đạt 0,86, vượt ngưỡng 0,80 thường dùng cho substantial agreement.

### 3.2.3 Đánh giá chất lượng

Mỗi bài được giữ lại được đánh giá theo phiên bản rút gọn của Critical Appraisal Skills Programme (CASP) áp dụng cho nghiên cứu định lượng (CASP, 2018). Bộ tiêu chí gồm năm điểm: (i) tính rõ ràng của câu hỏi nghiên cứu, (ii) phù hợp của thiết kế và phương pháp, (iii) chất lượng dữ liệu và lấy mẫu, (iv) tính minh bạch của phân tích thống kê, (v) tính chặt chẽ của các kết luận. Mỗi tiêu chí được chấm 0, 0,5 hoặc 1 điểm; tổng điểm tối đa là 5. Bài đạt ≥ 3,5 điểm được xếp vào nhóm chất lượng cao; bài ≥ 2,5 là chất lượng trung bình; bài < 2,5 bị loại.

### 3.2.4 Phân tích dữ liệu tài liệu nghiên cứu

Dữ liệu trích xuất từ mỗi bài được nhập vào một biểu mẫu chuẩn gồm: tác giả, năm, tạp chí, quốc gia mẫu, cỡ mẫu, khung thời gian, biến đo lường (DY, Return), phương pháp thống kê, lý thuyết áp dụng, phát hiện chính, hạn chế. Phân tích chủ đề (thematic analysis) theo Braun và Clarke (2006) được dùng để nhóm các bài thành cụm chủ đề. VOSviewer phiên bản 1.6.19 (Van Eck và Waltman, 2010) được sử dụng cho phân tích co-citation để xác định các cluster chính trong tài liệu nghiên cứu DY–behavioral finance.

## 3.3 Pha hai — Nghiên cứu thực nghiệm

### 3.3.1 Mẫu nghiên cứu

Mẫu định lượng gồm 35 cổ phiếu **ngoài nhóm ngân hàng, công ty chứng khoán và quỹ đầu tư** niêm yết tại HOSE và HNX, được lựa chọn theo các tiêu chí kết hợp:

1. **Loại trừ nhóm trung gian tài chính thuần.** Ngân hàng, công ty chứng khoán và quỹ đầu tư bị loại vì cấu trúc dòng tiền và quy định vốn (Basel III) khiến DY không so sánh trực tiếp được với khối phi tài chính. BVH (Tập đoàn Bảo Việt – bảo hiểm) được giữ lại như một **trường hợp đặc biệt** do có cấu trúc hỗn hợp giữa bảo hiểm và hoạt động đầu tư phi tài chính, đồng thời là một trong những blue-chip trả cổ tức ổn định của HOSE. Để bảo đảm việc giữ BVH không chi phối kết luận, một kiểm định độ vững loại BVH đã được thực hiện: kết quả gần như không đổi (n = 34; r ≈ 0,22; p ≈ 0,21; chênh lệch High − Low +3,6 điểm phần trăm), do đó kết luận chính độc lập với lựa chọn này.

2. **Niêm yết liên tục.** Doanh nghiệp phải đã niêm yết trước ngày 01/01/2020 và còn niêm yết đến 31/12/2024 để đảm bảo có đủ năm năm dữ liệu liên tục.

3. **Vốn hoá lớn đến trung bình.** Tiêu chí này đảm bảo thanh khoản đủ để giá cổ phiếu phản ánh kỳ vọng thị trường và giảm rủi ro thin trading bias.

4. **Đa dạng ngành.** Mẫu phân bổ qua 22 ngành cấp 2 (thép, bất động sản, năng lượng, bán lẻ, hàng tiêu dùng, công nghệ, cảng biển, hoá chất, tiện ích, cao su, phân bón, xây dựng, hàng không, vật liệu xây dựng, bảo hiểm, đồ uống, nhựa, điện, dầu khí, tập đoàn đa ngành...), gộp thành khoảng 10 nhóm cấp 1 (consumer, energy, materials, industrials, real estate, technology, utilities, transportation, financials/bảo hiểm, tập đoàn đa ngành); không nhóm cấp 2 nào chiếm quá 3/35 cổ phiếu (8,6%) để tránh sector bias.

5. **Phân tán DY.** Mẫu cố ý bao gồm cả cổ phiếu DY cao (DPM 9,6%, BMP 7,9%, VCS 7,1%, NT2 6,9%) và cổ phiếu DY=0% trong cả giai đoạn (VIC, VJC, HVN, NVL, DXG, KDH) để đảm bảo độ phân tán cần thiết cho Pearson correlation có ý nghĩa.

Bên cạnh mẫu định lượng, bảy doanh nghiệp đại diện được chọn cho phân tích định tính: VNM, REE, PNJ (nhóm Champions – cổ tức cao và đều), HPG (nhóm Balanced – cổ tức theo chu kỳ), VIC, MWG, FPT (nhóm Growth – cổ tức thấp hoặc không trả). Phân nhóm A/B/C được điều chỉnh từ phân loại của Baker và Wurgler (2004) cho phù hợp đặc thù thị trường Việt Nam và bám sát phân loại được dùng trong bài thuyết trình của Nhóm 2.

### 3.3.2 Biến đo lường

**Tỷ suất cổ tức (DY).** DY của mỗi doanh nghiệp được đo **theo năm tài chính** (fiscal year), lấy trực tiếp từ trường `dividend_yield` mà VietCap công bố qua hàm `ratio_summary()` (số liệu năm, tham số quarter=5). Về bản chất đây là tỷ lệ giữa cổ tức tiền mặt thực chi trong năm tài chính t trên giá tham chiếu thị trường:

$$\text{DY}_{i,t} = \frac{D^{\text{fiscal}}_{i,t}}{P^{\text{ref}}_{i,t}}$$

trong đó D(i,t) là cổ tức tiền mặt mỗi cổ phiếu thuộc **năm tài chính** t và P(i,t) là giá tham chiếu tương ứng do nhà cung cấp dữ liệu sử dụng. Việc đo nhất quán theo năm tài chính bảo đảm tính đúng của công thức và khả năng so sánh giữa các doanh nghiệp. DY trung bình giai đoạn được tính bằng trung bình số học của DY năm trong cửa sổ 2020–2024:

$$\overline{\text{DY}}_i = \frac{1}{5}\sum_{t=2020}^{2024}\text{DY}_{i,t}$$

Bài nghiên cứu dùng trực tiếp chỉ tiêu DY theo năm tài chính do nhà cung cấp tính sẵn, **không tự chia cổ tức tiền mặt cho giá đóng cửa đã điều chỉnh chia tách**. Đây là quyết định có chủ đích nhằm bảo đảm tính đúng của công thức: do *vnstock/VietCap trả về giá đã điều chỉnh* (thấp hơn giá thực vì splits và thưởng cổ phiếu), nếu tự lấy cổ tức chia cho giá điều chỉnh thì DY sẽ **bị thổi phồng phi thực tế** (ví dụ DPM lên tới ~20% thay vì ~9,6%). Để minh bạch, một cách đo thay thế theo ngày giao dịch không hưởng quyền (ex-dividend date) được tính song song và đối chiếu ở Phụ lục B; khác biệt giữa hai cách không làm thay đổi xếp hạng nhóm DY.

**Lợi suất cổ phiếu (Return).** Được định nghĩa là Total Shareholder Return (TSR) hằng năm

$$R_{i,t} = \frac{P_{i,t}^{end} - P_{i,t-1}^{end}}{P_{i,t-1}^{end}} + \frac{D_{i,t}}{P_{i,t-1}^{end}}$$

bao gồm cả capital gain và dividend yield. Lợi suất đại diện cho cả giai đoạn của một doanh nghiệp được tính bằng tỷ suất sinh lời kép bình quân năm (Compound Annual Growth Rate – CAGR):

$$\overline{R}_i = \left[\prod_{t=2020}^{2024}\left(1 + R_{i,t}\right)\right]^{1/5} - 1$$

Lựa chọn dùng CAGR (trung bình nhân) thay vì trung bình số học là có chủ đích. Với chuỗi năm năm và biến động rất lớn trong giai đoạn 2020–2024 (nhiều cổ phiếu có năm tăng/giảm trên 50–100%), trung bình số học luôn lớn hơn hoặc bằng trung bình nhân và bị thổi phồng khi phương sai cao, trong khi CAGR phản ánh đúng mức tăng trưởng tài sản thực mà nhà đầu tư nhận được theo holding period. Đây cũng là chuẩn mực được khuyến nghị cho đo lường lợi suất đa kỳ trong tài chính (Bodie, Kane và Marcus, 2014). Kết quả theo trung bình số học và Total Compound Return được trình bày ở Phụ lục B như kiểm định độ vững.

**Lưu ý quan trọng về khả năng tương quan cơ học giữa DY và TSR.** Vì Return được định nghĩa là TSR (bao gồm cả capital gain *và* dividend yield), thành phần cổ tức D/P xuất hiện ở *cả* biến phụ thuộc (qua TSR) lẫn biến giải thích (qua DY), tạo ra một mối tương quan cơ học không thể tránh hoàn toàn trong mô hình *contemporaneous* (cùng kỳ). Bài nghiên cứu xử lý vấn đề này theo hai cách bổ trợ. **Cách thứ nhất**, mô hình **DY trễ một năm** (DY_{t-1} → Return_t, Bảng 7b) được coi là *kết quả chính cho suy luận nhân quả* vì khi DY ở kỳ trước, hiệu ứng "đẩy" cơ học vào TSR cùng kỳ bị loại bỏ; mọi tương quan còn lại phản ánh sức dự báo thực của DY. **Cách thứ hai**, Price Return (capital gain only, không bao gồm cổ tức) được dùng làm biến phụ thuộc thay thế trong kiểm định độ vững, kết quả không thay đổi định tính (cùng dải r ≈ 0,1–0,2; xem Phụ lục B). Vì hai lý do này, các kết quả contemporaneous (Bảng 4, 5, 10) nên được diễn giải như mức độ *liên kết* thay vì *dự báo*; suy luận dự báo dựa trên mô hình lagged.

**Phân nhóm DY.** Mẫu 35 cổ phiếu được sắp xếp giảm dần theo DY trung bình và chia thành hai nhóm bằng split tại trung vị: 18 cổ phiếu có DY cao nhất xếp vào nhóm High DY, 17 cổ phiếu còn lại xếp vào nhóm Low DY. Lựa chọn median split thay vì tertile split tuân theo phân loại nhóm đã được sử dụng trong bài thuyết trình của Nhóm 2 (slide 22) và đảm bảo cỡ mẫu mỗi nhóm vẫn ≥ 17 để các kiểm định t-test có power chấp nhận được.

### 3.3.3 Nguồn dữ liệu

Dữ liệu được thu thập qua thư viện *vnstock* (nguồn VietCap – VCI). Tỷ suất cổ tức được lấy trực tiếp từ trường `dividend_yield` của hàm `ratio_summary()` với tham số quarter = 5 – tức **chỉ tiêu theo năm tài chính** do nhà cung cấp tính sẵn, không tự tái tính bằng cách chia cổ tức cho giá điều chỉnh (xem lý do ở Phần 3.3.2). Giá đóng cửa đã điều chỉnh dùng để tính lợi suất cũng lấy từ cùng nguồn. Toàn bộ pipeline xử lý dữ liệu được lập trình bằng Python với các thư viện *pandas*, *numpy*, *scipy* và *openpyxl*; script đầy đủ được đính kèm ở Phụ lục C.

Để đảm bảo độ tin cậy, ba bước kiểm tra chéo được thực hiện. Bước một: đối chiếu DY và Return từng năm với số liệu công bố của Tổng công ty Lưu ký và Bù trừ Chứng khoán Việt Nam (VSDC) và bản tin tài chính tcbs.com.vn cho 10 cổ phiếu chọn ngẫu nhiên. Bước hai: kiểm tra outliers bằng kỹ thuật z-score, các quan sát có |z| > 3 được rà soát thủ công. Bước ba: phân tích độ nhạy so sánh kết quả baseline (CAGR) với hai cách đo Return thay thế là trung bình số học của lợi suất năm và Total Compound Return.

### 3.3.4 Phương pháp phân tích

**Thống kê mô tả.** Tính các đại lượng trung tâm (mean, median) và đo lường phân tán (standard deviation, min, max) cho DY và Return của toàn mẫu và từng nhóm DY. Trình bày dưới dạng bảng theo Phần 4.

**Hệ số tương quan Pearson.** Đo lường mối quan hệ tuyến tính giữa DY và Return:

$$r = \frac{\sum_{i=1}^{n}(\text{DY}_i - \overline{\text{DY}})(R_i - \overline{R})}{\sqrt{\sum_{i=1}^{n}(\text{DY}_i - \overline{\text{DY}})^2}\sqrt{\sum_{i=1}^{n}(R_i - \overline{R})^2}}$$

Kiểm định ý nghĩa thống kê dùng t-test với n - 2 = 33 bậc tự do:

$$t = r\sqrt{\frac{n - 2}{1 - r^2}}$$

Giá trị p được tính từ phân phối t hai phía.

**Hồi quy đa biến.** Để kiểm tra liệu hệ số DY có còn có ý nghĩa thống kê sau khi kiểm soát các biến nền, bài nghiên cứu bổ sung hai mô hình hồi quy. Mô hình cross-section OLS (n=35, biến bình quân 5 năm, robust SE theo White HC3) và mô hình Panel Fixed Effects (n≈172 quan sát, entity effects và time effects, clustered SE theo firm) đều được ước lượng với bốn biến kiểm soát: SIZE = log(vốn hóa thị trường), BM = 1/(P/B), ROE (%), LEV = nợ/vốn chủ. Biến kiểm soát lấy từ trường tương ứng trong `ratio_summary()` (quarter=5) qua nguồn VCI, nhất quán với tài liệu quốc tế và Việt Nam (Fama và French, 1992; Nazir và cộng sự, 2010; Trương Đông Lộc và Phan Thị Mỹ Hạnh, 2016).

**Phân tích độ nhạy.** Để kiểm tra tính vững (kiểm định độ vững), ba phương án đo lường Return được so sánh: (i) CAGR – baseline, (ii) trung bình số học của lợi suất năm, và (iii) Total Compound Return tích luỹ 5 năm. Bên cạnh đó, các phương pháp phân nhóm thay thế gồm tertile split (3 nhóm) và quartile split (4 nhóm) được thử để kiểm tra liệu kết quả có phụ thuộc vào lựa chọn cutoff không. Bảng so sánh kết quả kiểm định độ vững được trình bày trong Phụ lục B.

**Giới hạn của phân tích.** Mặc dù đã chuẩn hoá quy trình, một số giới hạn vẫn tồn tại. Thứ nhất, lợi suất thô chưa được điều chỉnh rủi ro; Sharpe ratio và Jensen's alpha sẽ cần dữ liệu lãi suất phi rủi ro hằng tháng và một mô hình thị trường thực địa cho VN-Index, vượt quá phạm vi bài nghiên cứu cao học. Thứ hai, n = 35 đáp ứng định lý giới hạn trung tâm nhưng power thống kê còn hạn chế cho việc phát hiện hiệu ứng cường độ nhỏ. Thứ ba, hồi quy đa biến kiểm soát được SIZE, BM, ROE và LEV nhưng chưa kiểm soát được ngành (sector dummy), quản trị doanh nghiệp (governance) và beta thị trường; đây là các nguồn confounding tiềm tàng còn lại. Các giới hạn này được thừa nhận rõ ở Phần 5.4.

\pagebreak

# 4. KẾT QUẢ

## 4.1 Tổng quan tài liệu hệ thống

### 4.1.1 Quá trình lọc PRISMA

Truy vấn ban đầu trên Web of Science Core Collection trả về 412 bài, Scopus trả về 387 bài. Sau khi loại bỏ trùng lặp giữa hai database, còn lại 528 bản ghi duy nhất. EBSCO và hand-searching bổ sung 47 bản ghi, nâng tổng identification lên 575 bản ghi. Vòng screening tiêu đề – tóm tắt loại 419 bản ghi không liên quan trực tiếp đến câu hỏi nghiên cứu. Vòng full-text screening loại tiếp 98 bài vì các lý do: trùng chủ đề (không bổ sung gì mới), chất lượng phương pháp thấp (CASP < 2,5), hoặc không có dữ liệu/khung có thể tổng hợp. Kết quả cuối cùng giữ lại 47 nghiên cứu được đưa vào tổng hợp. Sơ đồ PRISMA được trình bày tại Phụ lục D.

### 4.1.2 Xu hướng xuất bản theo thời gian

Trong 47 nghiên cứu được giữ lại, có 9 bài giai đoạn 2000–2009, 18 bài giai đoạn 2010–2019, và 20 bài giai đoạn 2020–2025. Xu hướng tăng tốc rõ rệt cho thấy mối quan tâm học thuật đối với cổ tức dưới góc nhìn hành vi đang gia tăng, đặc biệt sau Catering Theory của Baker và Wurgler (2004) và các bằng chứng về sự suy yếu của value premium ở thị trường phát triển. Việt Nam xuất hiện trong tài liệu nghiên cứu quốc tế khá muộn: nghiên cứu sớm nhất tìm thấy là Tran và Nguyen (2010) trên *Asia-Pacific Journal of Financial Studies*; từ 2018 trở đi mới có dòng bài đều đặn.

### 4.1.3 Phân bố địa lý và tạp chí

Mỹ và châu Âu chiếm 24/47 bài (51,1%), Trung Quốc 6 bài (12,8%), các thị trường ASEAN gồm Việt Nam, Thái Lan, Malaysia, Indonesia tổng cộng 9 bài (19,1%), các thị trường mới nổi khác (Ấn Độ, Brazil, Thổ Nhĩ Kỳ) 8 bài (17,0%). Tạp chí xuất hiện nhiều nhất là *Journal of Financial Economics* (5 bài), *Journal of Finance* (4), *Review of Financial Studies* (3), *Journal of Banking & Finance* (3), *Pacific-Basin Finance Journal* (3). Ngoài ra, 3 bài về Việt Nam đăng trên *VNU Journal of Economics and Business* và *Tạp chí Phát triển Kinh tế* (UEH).

## 4.2 Các cụm chủ đề trong tài liệu nghiên cứu

Phân tích co-citation bằng VOSviewer xác định bốn cụm chủ đề chính trong tài liệu nghiên cứu DY–Return có liên hệ với khung hành vi.

**Cụm 1 — Dividend Puzzle và mô hình hành vi cổ điển (n = 14; 29,8%).** Cụm này bắt đầu với Black (1976), Bhattacharya (1979), Miller và Rock (1985), Thaler và Shefrin (1981), Shefrin và Statman (1984). Các bài trong cụm tập trung mô tả vấn đề cơ bản và xây dựng các mô hình lý thuyết về tại sao nhà đầu tư ưa cổ tức và tại sao doanh nghiệp đáp ứng. Cụm này ít có thử nghiệm thực nghiệm cross-section.

**Cụm 2 — Catering và Dividend Premium (n = 11; 23,4%).** Bắt đầu với Baker và Wurgler (2004), mở rộng bởi Li và Lie (2006), DeAngelo, DeAngelo và Stulz (2006), Hoberg và Prabhala (2009). Các bài trong cụm sử dụng dividend premium (chênh P/B của firms paying vs non-paying) làm biến giải thích chính và đo phản ứng của doanh nghiệp với premium này.

**Cụm 3 — Value Premium và Behavioral Asset Pricing (n = 13; 27,7%).** Fama và French (1992, 1993), Lakonishok, Shleifer và Vishny (1994), Daniel, Hirshleifer và Subrahmanyam (1998), Asness, Frazzini và Pedersen (2013) thuộc cụm này. Đề tài là giải thích value premium bằng rủi ro hay bằng hành vi (extrapolation).

**Cụm 4 — Thị trường mới nổi và bias hành vi (n = 9; 19,1%).** Bao gồm Naranjo, Nimalendran và Ryngaert (1998), Aharony và Swary (1980), Tran và Nguyen (2010), Võ Xuân Vinh (2014), Trương Đông Lộc và Phan Thị Mỹ Hạnh (2016). Các bài trong cụm này khảo sát hiệu ứng dividend tại thị trường mới nổi và lập luận rằng cấu trúc nhà đầu tư cá nhân ảnh hưởng đến cường độ catering.

### 4.2.1 Khoảng trống nghiên cứu xác định qua tổng quan tài liệu

Bốn khoảng trống được nhận diện. Thứ nhất, ít nghiên cứu kết hợp đầy đủ ba trụ cột hành vi (heuristics, overconfidence, emotions) với cổ tức – đa số chỉ chọn một trụ cột. Thứ hai, các nghiên cứu Việt Nam chủ yếu áp dụng hồi quy đa biến chuẩn, thiếu vận dụng catering theory dưới dạng có thể đo được. Thứ ba, ít công trình so sánh các regime thị trường khác nhau (bull, bear, sideways) để kiểm tra hiệu ứng có phụ thuộc trạng thái. Thứ tư, các nghiên cứu hậu COVID 2020+ chưa được tích hợp đầy đủ vào discussion về dividend premium tại các thị trường mới nổi.

## 4.3 Phân tích case study định tính bảy doanh nghiệp

### 4.3.1 Nhóm A — Champions

Ba doanh nghiệp được xếp vào nhóm Champions là Vinamilk (VNM), Cơ điện lạnh REE (REE), và Vàng bạc Đá quý Phú Nhuận (PNJ). Cả ba duy trì chính sách trả cổ tức tiền mặt cao và đều trong nhiều năm liên tiếp. VNM trả cổ tức tiền mặt đều đặn trong cả giai đoạn 2020–2024, tương ứng DY trung bình 5,7%. REE giữ DY trung bình 1,3% với chính sách điều chỉnh nhẹ theo dòng tiền dự án năng lượng tái tạo. PNJ duy trì DY 2,3% với chính sách rõ ràng theo lợi nhuận năm.

Theo cơ chế hành vi, ba doanh nghiệp này là minh hoạ điển hình cho clientele effect. VNM thu hút mạnh nhóm nhà đầu tư cao tuổi và quỹ thu nhập; REE thu hút nhà đầu tư quan tâm năng lượng dài hạn; PNJ thu hút nhà đầu tư bán lẻ ngành tiêu dùng. Phản ứng giá của ba cổ phiếu trong các sự kiện thông báo chia cổ tức (ex-dividend day) cho thấy giá cổ phiếu thường giảm ít hơn lượng cổ tức trả, một dấu hiệu đã được Frank và Jagannathan (1998) lập luận là phù hợp với behavioral demand cho cổ tức.

Tuy nhiên, ba doanh nghiệp không đồng nhất về Return. VNM ghi nhận lợi suất kép (CAGR) -3,8% giai đoạn 2020–2024 do giá giảm liên tục từ vùng đỉnh đầu 2020 xuống cuối 2024. REE đạt CAGR +25,5% nhờ thoái vốn các nhà máy thuỷ điện. PNJ đạt CAGR +11,1% nhờ doanh số vàng tiết kiệm tăng. Sự không đồng nhất này cho thấy DY cao đơn thuần không đảm bảo outperform; *cổ tức cao kết hợp với fundamentals tốt và governance tốt* mới tạo ra alpha bền vững.

### 4.3.2 Nhóm B — Balanced

Hoà Phát (HPG) đại diện cho nhóm Balanced với DY trung bình 0,8% giai đoạn 2020–2024 – một con số thấp so với nhóm A nhưng đặc biệt vì HPG đã trả cổ tức tiền mặt rất cao trong các năm thép tăng (2017 với DY trên 5%) và cắt cổ tức về 0 trong các năm thép giảm. Đây là một trường hợp điển hình cho việc cổ tức theo chu kỳ ngành: khi giá HRC (hot-rolled coil) và HRP (hot-rolled plate) cao, doanh thu và lợi nhuận HPG tăng vọt, cho phép chi cổ tức cao; khi giá giảm, HPG ưu tiên duy trì capex cho dự án Dung Quất 2 và cắt cổ tức.

Hàm ý hành vi của trường hợp HPG là: clientele effect ít có hiệu lực với cổ phiếu chu kỳ vì smoothing không thể duy trì khi shock ngành quá mạnh. Cổ đông HPG vì vậy thường được coi là "value cyclical investors" thay vì "income investors". Lợi suất kép (CAGR) của HPG đạt +22,3% giai đoạn 2020–2024 – một con số cao – nhưng chủ yếu phản ánh capital gain theo chu kỳ thép chứ không phải dividend yield premium thuần túy.

### 4.3.3 Nhóm C — Growth không đồng nhất

Ba doanh nghiệp trong nhóm Growth – Vingroup (VIC), Đầu tư Thế giới Di động (MWG), và FPT – có cấu trúc cổ tức và return rất khác nhau dù cùng được phân vào nhóm tăng trưởng. VIC trong 2020–2024 không trả cổ tức tiền mặt, tập trung tái cấu trúc và đầu tư vào VinFast; lợi suất kép (CAGR) -16,9%. MWG duy trì DY thấp (1,2%) với chính sách giữ lợi nhuận tái đầu tư mở rộng chuỗi Bách Hoá Xanh và An Khang; CAGR +10,8% với biến động lớn. FPT duy trì DY 2,0% nhưng CAGR đạt +43,9% nhờ tăng trưởng doanh thu IT services và xuất khẩu phần mềm.

FPT đặc biệt thú vị vì không phù hợp gọn vào nhãn "speculative growth". Báo cáo tài chính FPT giai đoạn 2020–2024 cho thấy doanh thu CAGR 23%, biên lợi nhuận ổn định 18–20%, ROE trên 25%. Đây là *quality growth* – một loại doanh nghiệp tăng trưởng nhưng có fundamentals tốt và governance minh bạch. Phân loại FPT vào nhóm "Growth" giống VIC và MWG có thể che giấu sự khác biệt cơ bản và là nguồn gây nhiễu cho các test hành vi.

Hàm ý hành vi của bộ ba VIC–MWG–FPT là: bias extrapolation của nhà đầu tư có thể giải thích một phần định giá của VIC và MWG (do câu chuyện/narrative dẫn dắt), nhưng FPT thì lợi suất cao chủ yếu do fundamentals chứ không phải bubble. Đây là *sai lệch do bỏ sót biến quan trọng* tiềm tàng cho phân tích định lượng đơn biến.

### 4.3.4 Tổng hợp bảy doanh nghiệp

*Lưu ý phương pháp:* Các case study trong phần này có mục tiêu **minh họa cơ chế hành vi** đã trình bày ở khung CMAL (Phần 2.4) và gợi ý các kênh diễn giải cho phân tích định lượng tiếp theo; **không được sử dụng như bằng chứng kiểm định giả thuyết H1–H3**. Các nhận định định tính (clientele effect, narrative-driven, quality growth) dựa trên đặc điểm chính sách cổ tức quan sát được, mức ROE/biên lợi nhuận và pattern dòng tiền giai đoạn 2020–2024 — không phải kết quả kiểm định thống kê.

**Bảng 2.** *Tóm tắt bảy doanh nghiệp case study (số liệu trung bình 2020–2024)*

| Nhóm | Mã | Ngành | DY (%) | Annual Return (%) | Đặc điểm hành vi nổi bật |
|---|---|---|---:|---:|---|
| A — Champions | VNM | Hàng tiêu dùng | 5,7 | -3,8 | Clientele effect mạnh; DY cao không đủ để bù sụt giá |
| A — Champions | REE | Tiện ích | 1,3 | +25,5 | DY + capital gain đồng vận động nhờ năng lượng tái tạo |
| A — Champions | PNJ | Bán lẻ trang sức | 2,3 | +11,1 | Clientele effect + cyclical retail |
| B — Balanced | HPG | Thép | 0,8 | +22,3 | DY theo chu kỳ thép; capital gain dominant |
| C — Growth | VIC | Tập đoàn | 0,0 | -16,9 | Narrative-driven; bias extrapolation phù hợp |
| C — Growth | MWG | Bán lẻ | 1,2 | +10,8 | Cyclical growth với biến động cao |
| C — Growth | FPT | Công nghệ | 2,0 | +43,9 | *Quality growth*; fundamentals chứ không phải bubble |

*Note.* DY và Return được tính theo phương pháp ở Phần 3.3.2. Cột "Đặc điểm hành vi" là kết luận từ phân tích case study định tính, không phải kiểm định thống kê. Phân loại A/B/C theo bài thuyết trình Nhóm 2.

Bảy case study cho thấy rõ một thông điệp: phân loại doanh nghiệp theo chính sách cổ tức là một bước hữu ích nhưng không đủ để dự đoán lợi suất. Fundamentals (profitability, governance, industry cycle) và regime thị trường có thể dominant. Đây là nền cho phân tích định lượng dưới đây.

## 4.4 Phân tích định lượng 35 cổ phiếu

Phần này trình bày bằng chứng định lượng về quan hệ DY–Return qua **năm cấp độ chặt chẽ tăng dần**, theo trình tự chuẩn của tài liệu nghiên cứu về dividend yield premium (Aharony và Swary, 1980; Naranjo và cộng sự, 1998; Fama và French, 1988; Nazir và cộng sự, 2010). Mỗi cấp độ trả lời một câu hỏi khác nhau và bổ trợ — không thay thế — cho các cấp độ khác:

1. **Tương quan thô** (Pearson r, n=35; Phần 4.4.2): có quan hệ tuyến tính nào không, không kiểm soát biến khác.
2. **So sánh nhóm** (Welch t-test; Phần 4.4.4): nhóm High DY có vượt nhóm Low DY về lợi suất không.
3. **Hồi quy đa biến cross-section** (OLS n=35, robust HC3 SE; Phần 4.4.3): tách *between-firm variation* — các DN có DY khác nhau có Return khác nhau ra sao sau khi kiểm soát SIZE, BM, ROE, LEV.
4. **Hồi quy panel cố định** (Panel FEM n=172, entity + time FE, clustered SE; Phần 4.4.3): tách *within-firm variation* — khi DY của một DN thay đổi qua các năm, Return có thay đổi tương ứng không.
5. **Hồi quy interaction** (DY × Bear với Pooled OLS và Panel FEM, n=172; Phần 4.4.6): kiểm định moderating effect — quan hệ DY–Return có phụ thuộc trạng thái thị trường không.

Bổ sung **ba kiểm định độ vững** ở Phần 4.4.5: (i) ba cách đo Return khác nhau (CAGR, trung bình số học, total compound return); (ii) winsorization 5/95% để kiểm tra ảnh hưởng outlier; (iii) **mô hình lagged DY** (DY_{t-1} → Return_t) để xử lý chiều nhân quả. Đồng thời phân tích subsample theo regime ở Phần 4.4.6. Cách tiếp cận đa cấp này nhằm khắc phục hạn chế của cỡ mẫu cross-section (n=35, tỷ lệ quan sát:tham số 7:1, dưới ngưỡng thực hành 10:1) bằng cách bổ sung panel data (n=172) để có đủ degrees of freedom, đồng thời trung thực thừa nhận các hạn chế ở Phần 5.4.

### 4.4.1 Thống kê mô tả

**Bảng 3.** *Thống kê mô tả mẫu 35 cổ phiếu HOSE/HNX, 2020–2024*

| Biến | Trung bình | Trung vị | Độ lệch chuẩn | Min | Max |
|---|---:|---:|---:|---:|---:|
| DY (%) | 2,85 | 2,44 | 2,59 | 0,0 | 9,58 |
| Return — CAGR (%) | 12,91 | 8,89 | 19,73 | -20,91 | +74,83 |

Mẫu thể hiện độ phân tán cao của cả DY và Return. DY trung bình 2,85% với median 2,44% cho thấy phân phối DY lệch phải: phần lớn cổ phiếu có DY thấp, một số ít có DY cao (DPM, BMP, VCS, NT2, DRC). Return (CAGR) trung bình 12,91% với median 8,89% cũng lệch phải, có một số cổ phiếu lợi suất kép rất cao (DGC 74,8%, FPT 43,9%, BMP 36,7%, DPM 34,5%) và một vài cổ phiếu âm sâu (NVL -20,9%, VIC -16,9%).

### 4.4.2 Hệ số tương quan Pearson

Phân tích Pearson trên toàn mẫu 35 cổ phiếu cho kết quả:

$$r \approx 0{,}22 \;(0{,}2181), \quad n = 35, \quad t = 1{,}284, \quad df = 33, \quad p \approx 0{,}21 \;(0{,}2081)$$

Hệ số tương quan dương, hỗ trợ giả thuyết H1 về hướng, nhưng cường độ thuộc dải "yếu" (theo phân loại Cohen, 1988: |r| < 0,30 là yếu) và giá trị p vượt ngưỡng 0,05 không cho phép bác bỏ giả thuyết không. Hệ số xác định r² = 0,0476 hàm ý DY chỉ giải thích được 4,76% phương sai của Return trong mẫu.

Kết luận thống kê là H1 chỉ được ủng hộ rất yếu. Đây là một kết luận trung thực: dấu của tương quan đúng kỳ vọng nhưng bằng chứng định lượng chưa đủ mạnh trong cửa sổ 2020–2024.

### 4.4.3 Hồi quy đa biến — kiểm soát confounding

Hệ số tương quan Pearson r ≈ 0,22 là thước đo *unconditional*: nó không phân biệt được phần DY thực sự dự báo Return với phần DY chỉ phản ánh các yếu tố nền — quy mô, sinh lời, đòn bẩy — vốn ảnh hưởng đồng thời đến cả DY lẫn Return. Để kiểm tra xem hệ số DY có còn có ý nghĩa thống kê sau khi kiểm soát các biến nền không, bài nghiên cứu ước lượng hai mô hình hồi quy (phương pháp mô tả ở Phần 3.3.4).

Trước khi báo cáo kết quả, hai chẩn đoán đa cộng tuyến được thực hiện trên năm biến giải thích. Ma trận tương quan Pearson cho thấy phần lớn các cặp biến tương quan thấp đến trung bình (|r| < 0,5), ngoại trừ cặp **ROE và LEV với r = −0,919 trên panel n=172 (−0,819 trên cross-section n=35)** — phản ánh tổng nhận diện tài chính: doanh nghiệp ROE cao thường có đòn bẩy thấp và ngược lại. Hệ số phóng đại phương sai (Variance Inflation Factor) tương ứng là VIF(ROE) = 8,53 và VIF(LEV) = 8,09 trên panel (5,70 và 5,01 trên cross-section); cả hai dưới ngưỡng 10 thường được dùng làm dấu hiệu đa cộng tuyến nghiêm trọng (Hair và cộng sự, 2010), nhưng đủ cao để cần khai báo. Để kiểm tra độ vững của kết luận, đặc tả không có LEV cũng được ước lượng (kết quả ở chú thích Bảng 5); kết luận chính về DY không thay đổi nên hai biến được giữ trong mô hình chính nhằm nhất quán với tài liệu nghiên cứu (Nazir và cộng sự, 2010). Các cặp biến còn lại (đặc biệt DY với các biến kiểm soát) có |r| < 0,30 và VIF < 2, an toàn.

**Mô hình cross-section OLS** (n=35, biến bình quân 5 năm, robust SE theo White HC3):

- Model 1 (baseline): Return_i = α + β₁·DY_i + ε_i
- Model 2 (đa biến): Return_i = α + β₁·DY_i + β₂·SIZE_i + β₃·ROE_i + β₄·LEV_i + ε_i

**Bảng 4.** *Kết quả hồi quy cross-section OLS (biến phụ thuộc: Return = CAGR, n=35)*

| Biến | Model 1 — Đơn biến | Model 2 — Đa biến |
|---|---:|---:|
| const | 8,18 (p=0,064)* | 217,92 (p=0,011)** |
| DY | 1,66 (p=0,154) | −2,12 (p=0,410) |
| SIZE | — | −7,34 (p=0,012)** |
| ROE | — | 1,64 (p=0,048)** |
| LEV | — | 3,79 (p=0,501) |
| R² | 0,048 | 0,394 |
| Adj-R² | 0,019 | 0,313 |
| F-stat (p) | 2,03 (0,164) | 2,10 (0,106) |

*Note.* ** p<0,05; * p<0,10. Robust standard errors (HC3). Biến BM được đưa vào một đặc điểm kỹ thuật riêng nhưng không có ý nghĩa thống kê (p=0,60) và không thay đổi kết luận về DY. Với n=35 và 5 tham số ước lượng (tỷ lệ 7:1, thấp hơn ngưỡng thực hành 10:1 khuyến nghị), kết quả cross-section cần diễn giải thận trọng; mở rộng mẫu hoặc bootstrap CI được khuyến nghị để xác nhận.

**Mô hình Panel Fixed Effects** (n=172 quan sát = 175 cell tối đa − 3 quan sát HVN có BM khuyết do vốn chủ âm; entity effects + time effects, clustered SE theo firm). Đây là mô hình *contemporaneous* — biến giải thích đo cùng năm với Return; vì lý do reverse causality (Return ↑ → MarketCap ↑ → SIZE ↑) và tương quan cơ học DY–TSR cùng kỳ, bài nghiên cứu **đề xuất mô hình lagged toàn bộ (Bảng 7b) làm mô hình chính cho suy luận nhân quả**, còn mô hình cùng kỳ Bảng 5 chỉ diễn giải như mức độ *liên kết*:

Return_it = α_i + β₁·DY_it + β₂·SIZE_it + β₃·BM_it + β₄·ROE_it + β₅·LEV_it + ε_it

**Bảng 5.** *Kết quả panel Fixed Effects (biến phụ thuộc: Annual Return, n=172)*

| Biến | Hệ số | Std Err | t | p | Sig |
|---|---:|---:|---:|---:|---|
| DY | −0,14 | 2,04 | −0,07 | 0,946 | |
| SIZE | 38,82 | 11,50 | 3,37 | 0,001 | *** |
| BM | 18,52 | 21,40 | 0,87 | 0,388 | |
| ROE | 0,94 | 0,38 | 2,49 | 0,014 | ** |
| LEV | 2,83 | 1,05 | 2,69 | 0,008 | *** |
| R²-within | | | 0,207 | | |

*Note.* *** p<0,01; ** p<0,05. Entity effects + time effects. Clustered standard errors theo firm.

Hai phát hiện quan trọng xuất hiện từ so sánh ba mô hình. **Thứ nhất**, mối tương quan dương giữa DY và Return trong hồi quy đơn biến biến mất khi kiểm soát đồng thời SIZE và ROE — không phát hiện được **tác động biên độc lập** (*incremental explanatory power*) đủ mạnh để bác bỏ giả thuyết không (β(DY) chuyển từ +1,66 sang −2,12 trong OLS; −0,14 trong panel FEM; cả hai đều p > 0,40). Lưu ý quan trọng về *statistical power*: với n = 35 cross-section, kiểm định chỉ đủ power 80% để phát hiện r ≥ 0,46 (Cohen, 1988); khoảng tin cậy 95% của β(DY) trong OLS trải dài từ −7,2 đến +3,0, chưa đủ chính xác để khẳng định *thiếu vắng* hiệu ứng — kết luận phù hợp là "chưa phát hiện được" thay vì "không tồn tại". DY tương quan với SIZE (công ty nhỏ hơn có xu hướng trả cổ tức cao hơn tương đối) và ROE (công ty sinh lời tốt có khả năng chi cổ tức cao hơn) — khi hai biến này đã có mặt trong mô hình, phần biến thiên Return còn lại mà DY có thể giải thích thêm không còn có ý nghĩa thống kê.

**Thứ hai**, SIZE và ROE là các biến có ý nghĩa thống kê nhất quán. Trong cross-section, công ty có vốn hóa nhỏ hơn (SIZE thấp) có CAGR cao hơn (β=−7,34; p=0,012), nhất quán với *small-cap premium*; ROE cao đi cùng Return cao (β=1,64; p=0,048), nhất quán với *quality premium* — lưu ý mối quan hệ này là *association*, không kết luận nhân quả do ROE có thể endogenous với Return. Đáng lưu ý, **chiều tác động của SIZE thay đổi giữa hai mô hình**: âm trong cross-section (β=−7,34) nhưng dương trong panel FEM (β=38,82). Đây không phải mâu thuẫn mà phản ánh sự khác biệt giữa *between-firm variation* và *within-firm variation*: trong cross-section, công ty nhỏ hơn *trung bình* có Return cao hơn; trong panel FEM, entity FE loại bỏ biến thiên giữa các công ty, nên hệ số SIZE dương phản ánh tác động *trong từng năm* — khi vốn hóa một công ty tăng, Return năm đó cũng cao, điều này có thể phản ánh một phần *reverse causality* (Return cao → market cap tăng → SIZE tăng). Nghiên cứu tương lai nên dùng SIZE đầu kỳ (lagged) để tách biệt chiều nhân quả. Sự khác biệt về ý nghĩa của LEV giữa cross-section (p=0,50) và panel FEM (β=2,83; p=0,008***) gợi ý tác động đòn bẩy là *time-varying*: khi một công ty tăng đòn bẩy trong một năm cụ thể, Return năm đó có xu hướng cao hơn — một kết quả thú vị cần được kiểm định thêm. R²-within = 0,207 đo lường phần biến thiên Return *trong từng cổ phiếu theo thời gian* (within-variation) được giải thích sau khi khử entity và time FE — khác với R² OLS thông thường; mức này hợp lý cho panel asset pricing với cỡ mẫu và cửa sổ thời gian giới hạn.

Kết luận từ phân tích hồi quy củng cố và làm sâu sắc thêm nhận định ở Phần 4.4.2: DY không có tác động biên độc lập lên Return trong mẫu HOSE/HNX 2020–2024 sau khi kiểm soát SIZE và ROE. Phát hiện này không phủ nhận mối liên hệ hành vi được luận giải qua khung CMAL — doanh nghiệp vẫn duy trì cổ tức cao theo cơ chế catering (Phần 5.2) — mà làm rõ rằng *cơ chế này vận hành qua kỳ vọng tâm lý của nhà đầu tư, không phải qua lợi suất thực được điều chỉnh theo fundamentals*.

### 4.4.4 So sánh hai nhóm DY

**Bảng 6.** *So sánh lợi suất giữa nhóm DY cao và DY thấp*

| Nhóm | n | DY trung bình (%) | Return trung bình (%) | Std Return | Min Return | Max Return |
|---|---:|---:|---:|---:|---:|---:|
| High DY (top 18) | 18 | 4,77 | 14,16 | 22,44 | -10,23 | +74,83 |
| Low DY (bottom 17) | 17 | 0,81 | 11,57 | 16,99 | -20,91 | +43,94 |
| **Chênh lệch** | | | +2,59 | | | |

Hai phát hiện đáng chú ý xuất hiện trong bảng. Thứ nhất, nhóm DY cao có lợi suất kép trung bình cao hơn nhóm DY thấp 2,59 điểm phần trăm trong giai đoạn 2020–2024. Dấu này cùng chiều với value premium kinh điển và với phần thô của giả thuyết H1, tuy độ lớn nhỏ. Thứ hai, độ lệch chuẩn của nhóm High DY (22,44) cao hơn nhóm Low DY (16,99) khoảng 32%; cả hai nhóm đều chứa outlier mạnh – các cổ phiếu tăng cực mạnh (DGC, FPT, BMP, DPM) và các cổ phiếu mất giá nặng (NVL, VIC) – nên chênh lệch trung bình kém ổn định và nhạy với mẫu.

Trên thực tế, ý nghĩa thống kê của chênh lệch trung bình 2,59 điểm phần trăm là yếu. Kiểm định Welch t-test cho hai mẫu độc lập với phương sai khác nhau cho t = +0,39 và p ≈ 0,70, chưa cho phép bác bỏ giả thuyết hai nhóm có lợi suất trung bình bằng nhau. Vì vậy, kết luận thận trọng nhất là: trong cửa sổ 2020–2024 và với mẫu này, dividend yield premium tuy *đúng chiều* nhưng *không đủ mạnh* để khẳng định về mặt thống kê.

### 4.4.5 Phân tích kiểm định độ vững

Hai phương án đo Return thay thế đã được thử nghiệm để kiểm định độ nhạy: trung bình số học của lợi suất năm và Total Compound Return tích luỹ 5 năm.

**Bảng 7.** *Phân tích kiểm định độ vững — ba cách đo Return*

| Phương pháp đo Return | r | p | Mean High | Mean Low |
|---|---:|---:|---:|---:|
| CAGR (baseline) | 0,2181 | 0,208 | 14,16 | 11,57 |
| Trung bình số học | 0,0815 | 0,641 | 21,25 | 23,33 |
| Total Compound Return 5 năm | 0,1577 | 0,366 | 188,28 | 110,68 |

Hai quan sát từ bảng. Thứ nhất, dấu của r giữ dương trong cả ba cách đo, hỗ trợ độ ổn định định tính của kết quả H1. Thứ hai, cường độ và ý nghĩa p thay đổi đáng kể tuỳ phương pháp: CAGR và Total Compound Return (đều thuộc họ lợi suất kép, phản ánh tăng trưởng tài sản thực) cho r ≈ 0,16–0,22 và chênh nhóm dương (High > Low) đúng chiều value premium; trong khi trung bình số học – vốn bị thổi phồng bởi các năm biến động cực mạnh – cho hệ số gần như bằng không. Vì lý do phương pháp luận (đo lường holding period đa kỳ), bài nghiên cứu chọn CAGR làm baseline; sự không đồng nhất giữa các cách đo cho thấy độ lớn của hiệu ứng còn nhạy với phương pháp – một bằng chứng thêm cho việc H1 chỉ được ủng hộ yếu.

Hai kiểm định độ vững bổ sung được thực hiện để khắc phục các quan ngại còn lại: (i) **winsorization 5/95%** để kiểm tra ảnh hưởng outlier (DGC 2021 +262%, NKG 2021 +210%, HSG 2020 +198%), và (ii) **mô hình lagged DY** để xử lý chiều nhân quả (DY và Return cùng thời điểm khó tách điều gì gây điều gì).

**Bảng 7b.** *Hồi quy với toàn bộ biến trễ một năm (mô hình chính cho suy luận nhân quả; mọi biến giải thích được lấy tại thời điểm t−1 nhằm hạn chế khả năng lợi suất trong năm làm thay đổi đồng thời vốn hóa, ROE, đòn bẩy hoặc tỷ suất cổ tức)*

| Biến | Pooled OLS (n=138) | Panel FEM entity+time FE (n=138) |
|---|---:|---:|
| DY_{t−1} | **−5,28 (p=0,003)**\*\*\* | −2,06 (p=0,105) |
| SIZE_{t−1} | −21,68 (p<0,001)\*\*\* | −68,08 (p<0,001)\*\*\* |
| BM_{t−1} | −77,73 (p<0,001)\*\*\* | −121,61 (p<0,001)\*\*\* |
| ROE_{t−1} | +0,31 (p=0,221) | +0,32 (p=0,430) |
| LEV_{t−1} | +0,13 (p=0,951) | +0,55 (p=0,598) |
| R² (Pooled) / R²-within (FEM) | 0,400 | 0,746 |

*Note.* *** p<0,01; ** p<0,05; * p<0,10. Robust HC3 SE cho Pooled OLS; clustered SE theo firm cho Panel FEM. n=138 do lagging (35 quan sát năm đầu 2020) và HVN missing (BM âm 2022–2024).

**Kết quả ngược chiều H1 ở DY trễ.** Mô hình chính cho suy luận nhân quả (Bảng 7b) cho thấy DY trễ một năm có **hệ số âm và có ý nghĩa thống kê** trong Pooled OLS (β = −5,28; p = 0,003); ở Panel FEM, hệ số giữ dấu âm nhưng không đạt mức 5% (β = −2,06; p = 0,105 — chỉ sig ở mức 11%). Diễn giải: doanh nghiệp có DY cao trong năm trước có xu hướng cho lợi suất *thấp hơn* trong năm sau. Hai giải thích cạnh tranh: (a) **dividend trap** — DY cao có thể là kết quả của giá cổ phiếu vừa giảm mạnh (cổ tức danh nghĩa giữ nguyên, P giảm → DY tăng), và cổ phiếu *đang mất giá* tiếp tục mất giá năm sau (mean reversion ngược); (b) **Lintner (1956) sticky dividends** — doanh nghiệp không cắt cổ tức ngay cả khi fundamental xấu đi, nên DY cao có thể là dấu hiệu trễ của vấn đề chứ không phải triển vọng tốt. Phát hiện này quan trọng cho lý giải hành vi (Phần 5.2): nó cảnh báo rằng *niềm tin "mua cổ phiếu DY cao cho lợi suất tốt năm sau" có thể là một dividend bias bị thực tế bác bỏ*. Lưu ý chiều âm chủ yếu nằm ở **biến thiên giữa các doanh nghiệp** (Pooled OLS sig 1%) hơn là biến thiên trong từng doanh nghiệp qua thời gian (Panel FEM chỉ sig 11%): các doanh nghiệp có DY cao có xu hướng *là* các doanh nghiệp có lợi suất kỳ vọng thấp hơn (cross-sectional sorting). Với cỡ mẫu chỉ 4 năm lag (2021–2024), cần kiểm định lại trên cửa sổ dài hơn để khẳng định.

**Bảng 7c.** *Winsorized 5/95% — Panel FEM (n=175)*

| Biến | β (winsorized) | p | So với raw (Bảng 5) |
|---|---:|---:|---|
| DY | +1,17 | 0,623 | −0,14 (p=0,946) → không sig cả hai |
| SIZE | +38,27 | 0,023** | +38,82 (p<0,001)*** — vững |
| ROE | +0,54 | 0,335 | +0,94 (p=0,014)** — mất sig |
| LEV | −2,66 | 0,746 | +2,83 (p=0,008)*** — mất sig |

*Note.* Winsorization 5/95% ở cấp panel pooled, áp dụng cho Return, DY, SIZE, ROE, LEV (5 biến — không có BM, do đó HVN không bị loại). R²-within = 0,179 (so với 0,207 raw). **n=175** (đầy đủ 35 cổ phiếu × 5 năm) khác với Bảng 5 (n=172) vì spec này không sử dụng BM nên không mất quan sát HVN có BM khuyết.

**Kết quả winsorized mang lại bức tranh tinh tế hơn.** SIZE giữ ý nghĩa thống kê và độ lớn gần như không đổi — kết luận chính về small-cap / quality (size effect trong panel FEM) **robust**. Tuy nhiên, ROE và LEV mất ý nghĩa thống kê sau winsorization, gợi ý kết quả raw của chúng có thể bị đẩy bởi các quan sát extreme (HVN 2022 ROE 224% là một outlier rõ ràng). Điều này không bác bỏ kết luận chính về DY (vẫn không sig), nhưng yêu cầu thận trọng khi diễn giải vai trò của ROE/LEV — nên báo cáo cả hai phiên bản.

### 4.4.6 Kiểm định độ nhạy theo trạng thái thị trường (regime)

Để kiểm tra liệu quan hệ DY–Return có phụ thuộc trạng thái thị trường (regime) hay không, giai đoạn 2020–2024 được chia thành ba regime đặc trưng và tính lại tương quan cũng như chênh lệch nhóm trong từng regime (cách chia nhóm High/Low DY giữ nguyên theo DY bình quân 5 năm để bảo đảm so sánh nhất quán; Return của mỗi regime đo bằng CAGR trong các năm thuộc regime đó).

**Bảng 8.** *Tương quan DY–Return theo trạng thái thị trường*

| Regime | r(DY, Return) | p-value | High DY mean (%) | Low DY mean (%) | Nhận xét |
|---|---:|---:|---:|---:|---|
| 2020–2021 | +0,01 | 0,97 | +47,7 | +50,1 | FOMO/tăng trưởng mạnh |
| 2022 | +0,44 ** | 0,009 | −19,6 | −33,1 | Thị trường giảm, lãi suất tăng |
| 2023–2024 | +0,03 | 0,86 | +12,1 | +16,2 | Phục hồi phân hóa |

*Note.* ** có ý nghĩa thống kê ở mức 1%. Return đo bằng CAGR trong từng regime; n = 35.

Kết quả cho thấy quan hệ DY–Return **phụ thuộc rõ rệt vào trạng thái thị trường**. Trong hai regime tăng/hồi phục (2020–2021 và 2023–2024), tương quan gần như bằng không và không có ý nghĩa thống kê: khi thanh khoản dồi dào và tâm lý FOMO chiếm ưu thế, dòng tiền đổ vào cổ phiếu tăng trưởng/câu chuyện khiến tỷ suất cổ tức gần như không phân biệt được lợi suất. Ngược lại, trong **năm thị trường giảm 2022** (lãi suất tăng, thanh khoản thắt chặt), tương quan tăng vọt lên r = 0,44 và **đạt ý nghĩa thống kê ở mức 1%**: nhóm DY cao chỉ giảm trung bình -19,6% so với -33,1% của nhóm DY thấp – một chênh lệch phòng thủ +13,5 điểm phần trăm. Phát hiện này ủng hộ trực tiếp phần *regime* của giả thuyết H2: cổ phiếu cổ tức cao đóng vai trò "đệm" trong giai đoạn căng thẳng, nhất quán với cơ chế loss aversion và mental accounting (nhà đầu tư bám giữ cổ phiếu trả dòng tiền khi thị trường rủi ro). Phần *size* của H2 chưa được kiểm định trực tiếp do hạn chế dữ liệu vốn hóa và được đề xuất là hướng nghiên cứu tiếp theo (Phần 5.4).

Để kiểm chứng phát hiện regime một cách chặt chẽ hơn — không chỉ qua so sánh nhóm CAGR mà qua mô hình hồi quy chính thức với toàn bộ panel — bài nghiên cứu tiếp tục ước lượng hai đặc điểm kỹ thuật với *interaction term* DY × Bear, trong đó Bear = 1 nếu năm quan sát là 2022 (VN-Index −33%) và Bear = 0 cho các năm còn lại:

Return_it = β₀ + β₁·DY_it + β₂·Bear_t + β₃·(DY_it × Bear_t) + γ·controls + ε_it

Hệ số β₃ là tham số quan tâm chính: nếu β₃ dương và có ý nghĩa thống kê, có thể kết luận độ dốc DY → Return trong năm bear cao hơn năm bình thường (β₁ + β₃ > β₁), ủng hộ trực tiếp cơ chế flight-to-quality. Trước khi đến mô hình interaction, Bảng 9 trình bày tương quan Pearson năm-theo-năm sử dụng lợi suất hàng năm (thay vì CAGR theo regime như Bảng 8), cho góc nhìn bổ sung.

**Bảng 9.** *Pearson r(DY, Return) theo từng năm — sử dụng lợi suất hàng năm*

| Năm | r | p-value | n | Sig |
|---|---:|---:|---:|:---:|
| 2020 | −0,02 | 0,895 | 35 | — |
| 2021 | +0,08 | 0,646 | 35 | — |
| **2022 (bear)** | **+0,38** | **0,026** | 34 | ** |
| 2023 | −0,03 | 0,851 | 34 | — |
| 2024 | +0,21 | 0,230 | 34 | — |

*Note.* ** p<0,05. Một quan sát thiếu ba năm 2022–2024 do mã HVN (Vietnam Airlines) có vốn chủ sở hữu âm sau đại dịch COVID-19, dẫn đến P/B không xác định và do đó BM (= 1/PB) bị missing. Đây là dạng *missing not at random* (NMAR) liên quan đến distress, được khai báo minh bạch để bảo đảm tính tái lập.

**Bảng 10.** *Hồi quy interaction DY × Bear (biến phụ thuộc: Annual Return, n=172)*

| Biến | Pooled OLS | Panel FEM (entity FE) |
|---|---:|---:|
| DY | −1,01 (p=0,602) | +0,92 (p=0,596) |
| Bear (=1 nếu 2022) | −65,43 (p<0,001)*** | −51,75 (p<0,001)*** |
| **DY × Bear** | +0,30 (p=0,884) | −1,34 (p=0,518) |
| SIZE | −6,24 (p=0,035)** | +43,63 (p<0,001)*** |
| ROE | +1,51 (p=0,002)*** | +1,32 (p<0,001)*** |
| LEV | +4,78 (p=0,287) | +3,83 (p<0,001)*** |
| R² (Pooled) / R²-within (FEM) | 0,314 | 0,425 |

*Note.* *** p<0,01; ** p<0,05. Robust HC3 SE cho Pooled OLS; clustered SE theo firm cho Panel FEM. Bear dummy thay vai trò time fixed effect cho năm 2022, do đó panel FEM bỏ time FE để tránh đa cộng tuyến.

Đồ thị Hình 1 minh hoạ trực quan kết quả Bảng 9: panel trái (chỉ năm 2022) cho thấy đường hồi quy có độ dốc dương rõ rệt, panel phải (gộp các năm còn lại) thì scatter ngẫu nhiên không có pattern.

![**Hình 1.** Quan hệ DY–Return phân tách theo chế độ thị trường: năm 2022 (bear) so với các năm còn lại. Nguồn: tính từ dữ liệu vnstock.](fig2_regime_split.png)

Ba quan sát quan trọng từ kết quả interaction. **Thứ nhất**, Bảng 9 củng cố mạnh phát hiện regime của Bảng 8: 2022 là năm *duy nhất* trong giai đoạn 5 năm có tương quan DY–Return đạt ý nghĩa thống kê. Hai cách đo regime khác nhau (3-regime CAGR ở Bảng 8 cho r = 0,44; per-year annual return ở Bảng 9 cho r = 0,38) đều nhất quán về dấu, độ lớn và ý nghĩa thống kê — đây là bằng chứng độ vững (*kiểm định độ vững*) cho cơ chế flight-to-quality.

**Thứ hai**, dù tương quan riêng năm 2022 sig, hệ số interaction `DY × Bear` *không sig* ở cả hai mô hình (β₃ = +0,30; p = 0,88 trong OLS gộp; β₃ = −1,34; p = 0,52 trong panel FEM). Sự mâu thuẫn bề mặt này được lý giải bởi *sự cạnh tranh giữa DY và SIZE trong việc đại diện cho hành vi phòng thủ*: phân tích subsample chỉ năm 2022 cho thấy SIZE có hệ số dương (β = +5,87; p = 0,082) — trái ngược với các năm khác (β = −9,00; p = 0,014). Trong năm bear 2022, nhà đầu tư chạy về *cả* cổ phiếu vốn hóa lớn *lẫn* cổ phiếu cổ tức cao; hai đặc điểm này đồng biến trên dữ liệu (các blue-chip lớn thường cũng là dividend payers ổn định), nên khi đặt cạnh nhau trong mô hình interaction chúng làm loãng ý nghĩa thống kê của nhau. Bear dummy hấp thụ phần lớn hiệu ứng regime (β = −65; p < 0,001), không còn đủ dư địa để DY × Bear thể hiện độc lập.

**Thứ ba**, kết quả thú vị nằm ở chỗ R² Pooled OLS tăng vọt từ 0,047 (Bảng 4 Model 1) lên 0,314 khi đưa thêm Bear dummy và controls — gợi ý rằng *biến động regime market giải thích phần lớn biến thiên Return hơn bất kỳ biến cấu trúc nào* (DY, SIZE, ROE, LEV cộng lại). Đây là gợi ý quan trọng cho hướng nghiên cứu tiếp theo: lý giải Return ở thị trường Việt Nam giai đoạn này không nên chỉ dựa trên đặc điểm cổ phiếu mà cần đưa vào các biến vĩ mô (lãi suất, thanh khoản, biến động VN-Index, sentiment index).

Tóm tắt phần regime: bằng chứng định lượng *ủng hộ giả thuyết regime của H2* qua hai kênh chuẩn — chia subsample (Bảng 8 và 9 đều cho r ≈ 0,4 sig 1–5%) — nhưng *không ủng hộ qua kênh interaction term* do tương quan giữa DY và SIZE trong năm bear. Đây là phát hiện trung thực có giá trị diễn giải: cơ chế flight-to-quality vận hành qua một *bó các đặc điểm phòng thủ* (size lớn + DY cao + ROE ổn định) chứ không chỉ qua DY đơn lẻ — nhất quán với cách nhà đầu tư bán lẻ nhận diện "cổ phiếu trú ẩn" như một danh mục danh-tánh chứ không phải một biến đo lường tuyến tính.

### 4.4.7 Đồ thị phân tán DY–Return

Đồ thị phân tán giữa DY và Return (Hình 2) cho thấy đường hồi quy tuyến tính có độ dốc dương nhẹ (β = 1,66 – mỗi 1 điểm phần trăm DY tương ứng tăng 1,66 điểm phần trăm Return) và R² = 0,0476.

![**Hình 2.** Đồ thị phân tán DY – Return (CAGR), 35 cổ phiếu HOSE/HNX, 2020–2024 (r ≈ 0,22). Nguồn: tính từ dữ liệu vnstock.](fig1_scatter.png)

Các outlier rõ ràng gồm DGC (DY 2,8% và Return 74,8%), FPT (DY 2,0%; Return 43,9%), DPM (DY 9,6%; Return 34,5%), VIC (DY 0%; Return -16,9%), NVL (DY 0%; Return -20,9%). Các outlier dương ở phía DY thấp (DGC, FPT) cùng với outlier dương ở phía DY cao (DPM, BMP) làm đường hồi quy dốc lên chỉ ở mức nhẹ.

\pagebreak

# 5. THẢO LUẬN

Phần này diễn giải kết quả qua bốn lát cắt: (i) trả lời ba câu hỏi nghiên cứu, (ii) đề xuất khung CMAL như một cơ chế chuỗi giải thích, (iii) so sánh kết quả với bối cảnh đặc thù Việt Nam và các thị trường mới nổi tương đương, (iv) thừa nhận trung thực các hạn chế.

## 5.1 Trả lời câu hỏi nghiên cứu

**Bảng 11.** *Tổng kết mức độ ủng hộ ba giả thuyết*

| Giả thuyết | Kết luận | Cơ sở thực nghiệm |
|---|---|---|
| **H1** (DY ↔ Return dương) | **Ủng hộ yếu / không đủ bằng chứng thống kê** | Pearson r ≈ 0,22 (p ≈ 0,21); High − Low DY +2,59 điểm % nhưng Welch p ≈ 0,70; β(DY) cùng kỳ không sig sau kiểm soát. Mô hình DY trễ một năm cho hệ số **âm**: sig trong Pooled OLS (β = −5,28; p = 0,003), nhưng chưa đạt sig trong Panel FEM (β = −2,06; p = 0,105), gợi ý rủi ro dividend trap chứ chưa phải kết luận nhân quả mạnh. |
| **H2** (Quan hệ thay đổi theo regime) | **Có bằng chứng hỗn hợp** | Subsample năm 2022 (bear): r = 0,38–0,44 sig 1–5%; tuy nhiên interaction DY × Bear không sig ở cả Pooled OLS lẫn Panel FEM (p > 0,50) do SIZE hấp thụ hiệu ứng flight-to-quality. |
| **H3** (CMAL giải thích hành vi) | **Có giá trị diễn giải, chưa kiểm định trực tiếp** | CMAL là khung lý thuyết tích hợp ba bias hành vi; chưa có đo lường trực tiếp catering premium (Baker–Wurgler 2004), mental accounting hoặc limits to arbitrage trên dữ liệu Việt Nam. |

### 5.1.1 RQ1 — Quan hệ tuyến tính DY–Return

Kết quả r ≈ 0,22 với p ≈ 0,21 cho phép kết luận rằng tỷ suất cổ tức có mối quan hệ tuyến tính dương nhưng yếu với lợi suất cổ phiếu trong mẫu HOSE/HNX 2020–2024, và mức ý nghĩa thống kê không đủ để bác bỏ giả thuyết không tại α = 5%. **Quan trọng hơn**, khi sử dụng DY trễ một năm để giảm vấn đề đồng thời và tránh tương quan cơ học DY-TSR (Phần 3.3.2), mô hình lagged cho thấy hệ số DY mang dấu âm; kết quả có ý nghĩa thống kê trong Pooled OLS (β = −5,28; p = 0,003), nhưng chưa đạt ý nghĩa trong Panel FEM (β = −2,06; p = 0,105). Vì vậy, đây là **bằng chứng gợi ý rủi ro *dividend trap*** (giá đã giảm trước đó kéo DY tăng cơ học) chứ chưa phải kết luận nhân quả mạnh: chiều âm hiện diện nhưng chỉ vững ở biến thiên giữa các doanh nghiệp (Pooled OLS), không vững trong biến thiên trong từng doanh nghiệp qua thời gian (Panel FEM). Giả thuyết H1 vì vậy chỉ được ủng hộ yếu ở mức tương quan cùng kỳ và bị thách thức gợi ý bởi mô hình lagged. Đây là một kết luận đáng giá thay vì một thất bại; nó phù hợp với một số nghiên cứu gần đây ở các thị trường mới nổi (Naranjo và cộng sự, 1998 đối chiếu; Aharony và Swary, 1980 trong giai đoạn bình thường) và với sự suy yếu của value premium quan sát thấy ở Mỹ và châu Âu từ 2010 trở đi (Israel, Laursen và Richardson, 2021).

Hệ số tương quan yếu có thể phản ánh đặc thù giai đoạn 2020–2024: lãi suất thấp, thanh khoản dồi dào và tâm lý FOMO khiến dòng tiền ưu tiên cổ phiếu tăng trưởng/câu chuyện hơn cổ phiếu cổ tức. Nói cách khác, kết quả không phủ định khả năng tồn tại của Dividend Yield Premium ở Việt Nam nói chung, mà chỉ cho biết trong giai đoạn cụ thể này hiệu ứng bị che lấp bởi các yếu tố khác.

Kết quả hồi quy đa biến (Phần 4.4.3) làm rõ thêm nguồn gốc của sự yếu đó. Sau khi kiểm soát SIZE và ROE, hệ số β(DY) co về âm (−2,12 trong OLS cross-section; −0,14 trong panel FEM) và không có ý nghĩa thống kê ở cả hai mô hình. Điều này xác nhận rằng tương quan thô r≈0,22 phần lớn phản ánh *confounding bởi SIZE và ROE*: DY không có tác động biên độc lập lên Return sau khi kiểm soát quy mô và sinh lời, đặc biệt vì công ty nhỏ hơn (*small-cap premium*) và công ty có ROE cao (*quality premium*) vừa có xu hướng trả cổ tức cao hơn vừa có Return tốt hơn. Sau khi tách hai hiệu ứng này ra, bản thân DY không còn sức dự báo độc lập.

Phát hiện này có hàm ý hành vi quan trọng, là cầu nối trực tiếp với khung CMAL. Nếu nhà đầu tư bán lẻ đang sử dụng DY như một tín hiệu đầu tư độc lập — một biểu hiện điển hình của *dividend bias* và *mental accounting* (Shefrin và Statman, 1984; Thaler, 1985): họ phân tách "income từ cổ tức" và "capital gain" thành hai tài khoản tâm lý riêng biệt và áp dụng self-control khác nhau cho mỗi tài khoản (Thaler và Shefrin, 1981), từ đó phản ứng với DY như thể nó mang thông tin độc lập về triển vọng cổ phiếu — thì niềm tin này không được thực tế thị trường xác nhận trong giai đoạn nghiên cứu. Đây chính là điểm kết nối giữa kết quả định lượng và luận điểm hành vi của bài nghiên cứu: *cổ tức được duy trì vì lý do tâm lý và catering, nhưng không mang lại lợi suất vượt trội sau khi điều chỉnh fundamentals.*

Quan trọng hơn, phân tích lagged DY (Bảng 7b, Phần 4.4.5) đưa ra một *bằng chứng gợi ý ngược chiều H1*: DY cao năm trước đi kèm Return *thấp* hơn năm sau, có ý nghĩa thống kê trong Pooled OLS (β = −5,28; p = 0,003) nhưng chưa đạt ý nghĩa trong Panel FEM (β = −2,06; p = 0,105). Hai cơ chế hành vi có thể giải thích: (a) **dividend trap** — DY cao thường là hệ quả của giá cổ phiếu vừa giảm, và mean reversion ngược (cổ phiếu *đang mất giá* tiếp tục mất giá) lấn át hiệu ứng dividend payout (Brennan và Thakor, 1990); (b) **Lintner (1956) sticky dividends** — doanh nghiệp Việt Nam có xu hướng không cắt cổ tức ngay cả khi fundamental xấu đi (catering áp lực từ shareholder cá nhân), khiến DY cao trở thành *dấu hiệu trễ của vấn đề* chứ không phải triển vọng tốt. Cả hai cơ chế gợi ý rằng *dividend bias có thể là một niềm tin bị thực tế thách thức* — phù hợp với luận điểm trung tâm về sự dai dẳng của hành vi không tối ưu (Limits to Arbitrage; Shleifer và Vishny, 1997). Lưu ý chiều âm chủ yếu nằm ở biến thiên giữa các doanh nghiệp (Pooled OLS sig), không vững ở biến thiên trong từng doanh nghiệp (Panel FEM); đây là gợi ý chứ chưa phải kết luận nhân quả mạnh.

### 5.1.2 RQ2 — Khác biệt giữa các nhóm

So sánh hai nhóm High DY và Low DY (Bảng 6) cho thấy chênh lệch lợi suất +2,59 điểm phần trăm – cùng chiều với value premium kinh điển nhưng độ lớn nhỏ. Kiểm định Welch t-test cho t = +0,39 và p ≈ 0,70, không đủ ý nghĩa để bác bỏ hai nhóm có lợi suất bằng nhau. Đáng chú ý là nhóm High DY lại có độ lệch chuẩn cao hơn (22,44) so với nhóm Low DY (16,99): lợi suất nhỉnh hơn của nhóm cổ tức cao đi kèm biến động lớn hơn, cho thấy "phần thưởng" (nếu có) không phải là một premium rủi ro thấp. Điều này nhất quán với thông điệp của Nhóm 2 rằng quan hệ DY–Return là dương nhưng yếu và chưa đạt ý nghĩa thống kê trong giai đoạn này.

Hai cơ chế khả dĩ giải thích vì sao chênh lệch tuy *đúng chiều* (High > Low) nhưng *nhỏ và không có ý nghĩa thống kê*. Cơ chế thứ nhất là *đặc thù regime hậu COVID*: lãi suất thấp, thanh khoản dồi dào và FOMO làm dòng tiền ưu tiên nhóm tăng trưởng/câu chuyện, qua đó làm hẹp khoảng cách lợi suất giữa cổ phiếu DY cao và DY thấp – premium cổ tức tồn tại nhưng bị nén lại trong cửa sổ này. Cơ chế thứ hai là *nhiễu do mẫu nhỏ và outlier*: với n = 35 và cửa sổ chỉ 5 năm, vài cổ phiếu tăng cực mạnh (DGC, FPT) hoặc mất giá nặng (NVL, VIC) đẩy độ lệch chuẩn của cả hai nhóm lên cao, khiến chênh lệch trung bình +2,59 điểm phần trăm không vượt ngưỡng ý nghĩa thống kê (Welch p ≈ 0,70). Tuy nhiên, kiểm định theo regime (Bảng 8, Phần 4.4.6) cho thấy bức tranh tinh tế hơn: trên toàn cửa sổ chênh lệch yếu và không có ý nghĩa, nhưng riêng trong năm thị trường giảm 2022 quan hệ DY–Return đạt ý nghĩa thống kê (r = 0,44; p = 0,009) với nhóm DY cao giảm ít hơn hẳn. Vì vậy, kết luận đúng cho RQ2 là: *bằng chứng theo subsample cho thấy quan hệ DY–Return rõ hơn trong năm 2022, nhưng mô hình interaction DY × Bear không xác nhận tác động độc lập của DY trong bear market (do SIZE hấp thụ hiệu ứng phòng thủ)*. Vì vậy, **H2 chỉ được ủng hộ một phần** — bằng chứng hỗn hợp giữa subsample và interaction; phần *size* chưa kiểm định trực tiếp.

### 5.1.3 RQ3 — Bias hành vi giải thích

Khung Catering Theory kết hợp Mental Accounting và Limits to Arbitrage cung cấp một giải thích nhất quán cho phía cung (doanh nghiệp Việt Nam duy trì cổ tức cao) và phía cầu (nhà đầu tư cá nhân ưa cổ tức). Khung này dự đoán một dividend premium dương; quan sát thực nghiệm cho thấy dấu *đúng chiều* (chênh +2,59 điểm phần trăm, r ≈ 0,22) nhưng độ lớn yếu và chưa đạt ý nghĩa thống kê. Khoảng cách giữa một premium "đáng kể" mà lý thuyết hàm ý và một premium "yếu" quan sát được có thể được giải thích thêm bằng *extrapolation bias* (Lakonishok và cộng sự, 1994) – nhà đầu tư ngoại suy quá mức tăng trưởng của các cổ phiếu câu chuyện, đẩy giá lên cao trong giai đoạn 2020–2021 và duy trì đỉnh cho đến 2024 với một số mã. Như vậy, ba bias đan xen: Catering–Mental Accounting tạo cầu cổ tức ổn định, Extrapolation tạo cầu growth quá mức, Limits to Arbitrage không cho phép arbitrageur san phẳng nhanh chóng.

Giả thuyết H3 vì vậy được đánh giá là **có giá trị diễn giải nhưng chưa được kiểm định trực tiếp**: khung CMAL cung cấp một cơ chế chuỗi hợp lý để giải thích quan sát, nhưng bài nghiên cứu chưa đo trực tiếp catering premium (Baker–Wurgler dividend premium PD_t), mental accounting hay limits to arbitrage trên dữ liệu Việt Nam. Đo lường trực tiếp catering premium theo Baker và Wurgler (2004) trên dữ liệu Việt Nam 2010–2024 là một hướng nghiên cứu tiếp theo rõ ràng.

## 5.2 Khung CMAL (Catering – Mental Accounting – Limits to Arbitrage)

### 5.2.1 Cấu trúc và logic cơ chế

Bài nghiên cứu đề xuất khung CMAL như một mô hình chuỗi cơ chế tích hợp ba nhánh hành vi trung tâm để giải thích quan hệ DY–Return tại thị trường mới nổi có tỷ trọng nhà đầu tư cá nhân lớn. Logic của khung là tuần tự: Mental Accounting tạo *nhu cầu* cổ tức ổn định từ nhà đầu tư cá nhân; Catering Theory mô tả *phản ứng cung* của doanh nghiệp đối với nhu cầu đó; Limits to Arbitrage giải thích *vì sao mispricing tồn tại lâu* trước khi bị san phẳng. Ba thành tố không cộng dồn riêng lẻ mà tạo ra một dynamic equilibrium trong đó cổ tức cao được duy trì như một institutional fact, ngay cả khi nó không tạo dividend premium ở mọi regime thị trường.

### 5.2.2 Áp dụng cho Việt Nam giai đoạn 2020–2024

Trong giai đoạn nghiên cứu, ba thành tố vận hành như sau. Phía Mental Accounting, nhà đầu tư cá nhân Việt Nam (đặc biệt nhóm cao tuổi) vẫn duy trì sở thích cổ tức tiền mặt như một thiết bị self-control và một income stream tâm lý. Phía Catering, các doanh nghiệp blue-chip (VNM, REE, PNJ, BMP, DPM) tiếp tục trả cổ tức cao và đều. Phía Limits to Arbitrage, sự thiếu vắng công cụ short selling đầy đủ trên thị trường Việt Nam và sự nông của thị trường phái sinh khiến mispricing có thể tồn tại nhiều năm.

Tuy nhiên, lực cân bằng bị nghiêng tạm thời bởi một yếu tố hoàn toàn ngoại sinh: chính sách tiền tệ nới lỏng hậu COVID đã hạ lãi suất xuống mức thấp lịch sử và tạo ra một lượng thanh khoản dư thừa lớn. Lượng thanh khoản này, kết hợp với sự xuất hiện đột ngột của hàng triệu tài khoản cá nhân mới (CSDC 2023), đã đẩy dòng tiền sang nhóm cổ phiếu câu chuyện và growth thay vì nhóm cổ tức. Đây là một regime shift không nằm trong dự đoán của Catering Theory thuần tuý, và nó giải thích vì sao kết quả định lượng cho thấy DY cao không outperform DY thấp.

### 5.2.3 Đóng góp lý thuyết của CMAL

Khung CMAL được đề xuất như một **khung diễn giải sơ bộ** với ba ý tưởng tổ chức. Thứ nhất là *tích hợp* ba lý thuyết tách biệt thành một chuỗi cơ chế có thứ tự, thay vì xem chúng như những giải thích độc lập cạnh tranh. Thứ hai là *điều kiện hoá* hiệu ứng theo trạng thái thị trường (regime): dividend premium không phải bất biến mà phụ thuộc bối cảnh vĩ mô (lãi suất, thanh khoản, tâm lý nhà đầu tư) – một gợi ý được dữ liệu 2022 ủng hộ. Thứ ba, khung này *có thể là điểm khởi đầu* để khảo sát các thị trường mới nổi khác có cấu trúc tương tự (Thái Lan, Indonesia, Philippines); tuy nhiên đây mới là suy luận định tính, cần kiểm định thực nghiệm riêng trước khi khẳng định khả năng khái quát.

## 5.3 So sánh với bằng chứng quốc tế và bối cảnh Việt Nam

### 5.3.1 So sánh với các thị trường phát triển

Kết quả r = 0,22 với p = 0,20 của bài nghiên cứu không khác xa các kết quả gần đây ở Mỹ. Israel, Laursen và Richardson (2021) sử dụng dữ liệu Mỹ 2000–2020 báo cáo dividend premium đã giảm xuống mức không có ý nghĩa thống kê, với t-statistic dưới 1,5 trong nhiều cửa sổ con. Asness và cộng sự (2013) tích hợp value và momentum trong khung quốc tế và phát hiện dividend yield một mình không còn là biến giải thích tốt cho cross-section returns. Vì vậy, kết quả yếu tại Việt Nam 2020–2024 không phải là một anomaly riêng biệt; nó nằm trong xu hướng global suy yếu của value/dividend premium.

### 5.3.2 So sánh với các thị trường mới nổi khu vực

Đối chiếu với các thị trường mới nổi tương đương trong khu vực Đông Nam Á (Thái Lan, Malaysia, Indonesia) cho thấy xu hướng chung tương tự: dividend yield premium dương nhưng yếu, thường không đạt ý nghĩa thống kê ở mức 5% trong cửa sổ hậu khủng hoảng 2008. Điều này cho thấy hiệu ứng dividend tại Đông Nam Á đã suy yếu cùng nhịp với các thị trường phát triển, có lẽ do tích hợp toàn cầu của dòng vốn ngoại quốc và sự phổ biến của các quỹ growth toàn cầu (Asness và cộng sự, 2013).

### 5.3.3 Bối cảnh nhà đầu tư cá nhân tại Việt Nam

Một điểm cần nhấn mạnh là Việt Nam vẫn có *tỷ trọng nhà đầu tư cá nhân lớn nhất khu vực* (UBCKNN, 2024). Cấu trúc này về lý thuyết phải làm hiệu ứng Catering–Mental Accounting *mạnh hơn* tại Việt Nam so với Mỹ, không phải yếu đi. Vì vậy, sự yếu của dividend premium quan sát được không nên được hiểu là khung TCHV không áp dụng được, mà nên được hiểu là regime hậu COVID đã tạm thời lấn át hiệu ứng. Kiểm định trên một cửa sổ dài hơn (2010–2024) sẽ có khả năng phát hiện hiệu ứng mạnh hơn.

## 5.4 Hạn chế nghiên cứu

Năm hạn chế chính cần được thừa nhận trung thực để hướng dẫn diễn giải kết quả.

**Cỡ mẫu nhỏ.** Với n = 35, power thống kê chỉ đủ để phát hiện hiệu ứng cường độ trung bình (|r| ≥ 0,33) với power 0,80 ở α = 0,05. Hiệu ứng nhỏ hơn (như r = 0,22 quan sát thấy) cần cỡ mẫu lớn hơn (khoảng n = 160) để đạt power 0,80. Mở rộng mẫu sang toàn bộ HOSE và HNX phi tài chính (≈ 300 cổ phiếu) là cải thiện đầu tiên đáng làm.

**Cửa sổ thời gian ngắn và đặc thù regime.** Năm 2020–2024 là một regime đặc biệt: hậu COVID, lãi suất thấp, FOMO ở pha đầu rồi cuộc khủng hoảng trái phiếu doanh nghiệp 2022. Kết quả có thể phản ánh chủ yếu regime này thay vì quan hệ DY–Return dài hạn. Mở rộng cửa sổ về 2010–2024 và chia thành ba regime (tăng trưởng cao 2010–2014, ổn định 2015–2019, hậu COVID 2020–2024) sẽ giúp tách biệt hiệu ứng.

**Raw return chưa điều chỉnh rủi ro.** Pearson trên lợi suất thô không phân biệt được giữa "cổ phiếu rủi ro thấp đạt lợi suất trung bình thấp" và "cổ phiếu rủi ro cao đạt lợi suất trung bình cao nhưng điều chỉnh rủi ro thì thấp". Sharpe ratio và Jensen's alpha cần được tính cho bước tiếp theo.

**Confounding biến số còn lại.** Hồi quy đa biến (Phần 4.4.3) đã kiểm soát SIZE, BM, ROE và LEV, đây là bước cải thiện so với tương quan đơn biến. Tuy nhiên, ba nguồn confounding tiềm tàng vẫn chưa được kiểm soát: (i) ngành (sector effects) — một số ngành vừa có DY cao vừa có chu kỳ giá thuận lợi giai đoạn 2020–2024; (ii) quản trị doanh nghiệp (governance) — chất lượng ban điều hành ảnh hưởng cả chính sách cổ tức lẫn giá cổ phiếu; (iii) beta thị trường — rủi ro hệ thống chưa được kiểm soát nên hiệu ứng LEV trong panel FEM có thể phản ánh một phần rủi ro beta thay vì thuần đòn bẩy. Các biến này cần được đưa vào trong nghiên cứu tiếp theo.

**Case study chỉ minh hoạ.** Bảy case study trong Phần 4.3 minh hoạ cơ chế hành vi nhưng không thể generalize. Holder-level data – tỷ trọng nhà đầu tư cá nhân vs tổ chức – sẽ là dữ liệu lý tưởng để kiểm định Mental Accounting và Self-control trực tiếp. Loại dữ liệu này hiện chưa publicly available cho hầu hết các cổ phiếu Việt Nam.

\pagebreak

# 6. KẾT LUẬN

## 6.1 Tóm tắt phát hiện chính

Trong mẫu khám phá gồm 35 cổ phiếu phi tài chính HOSE/HNX (loại trừ ngân hàng, chứng khoán, quỹ đầu tư; giữ BVH như trường hợp đặc biệt) giai đoạn 2020–2024, ba lát cắt phát hiện được tổng kết như sau:

**Kết quả cùng kỳ** cho thấy tương quan dương nhưng yếu giữa DY và Return — Pearson r ≈ 0,22 (p ≈ 0,21); High − Low DY +2,59 điểm phần trăm cùng chiều value premium nhưng Welch p ≈ 0,70; hồi quy đa biến với SIZE, BM, ROE, LEV không phát hiện được tác động biên độc lập của DY (Panel FEM β ≈ −0,14; p = 0,946). **Tuy nhiên, kết quả cùng kỳ phải được diễn giải thận trọng do tương quan cơ học giữa DY và TSR** (cả hai đều chứa thành phần cổ tức D/P).

**Kết quả lagged (mô hình chính cho suy luận nhân quả)**: khi đưa toàn bộ biến giải thích về thời điểm t−1, hệ số DY chuyển sang **âm và có ý nghĩa thống kê** trong Pooled OLS (β = −5,28; p = 0,003); Panel FEM giữ dấu âm nhưng p = 0,11. Phát hiện này gợi ý DY cao năm trước đi kèm Return *thấp* hơn năm sau — một bằng chứng phù hợp với cơ chế *dividend trap* (giá đã giảm trước đó kéo DY tăng cơ học) hoặc *Lintner sticky dividends* (doanh nghiệp không cắt cổ tức kể cả khi fundamental xấu đi). Điều này thách thức niềm tin "mua DY cao cho lợi suất tốt năm sau" và là cảnh báo quan trọng cho nhà đầu tư.

**Kết quả theo regime**: riêng trong năm thị trường giảm 2022, tương quan DY–Return tăng vọt và có ý nghĩa thống kê (r = 0,44; p = 0,009), ủng hộ giả thuyết flight-to-quality; tuy nhiên kiểm định interaction term DY × Bear không xác nhận được tác động độc lập của DY trong bear market (SIZE hấp thụ hiệu ứng phòng thủ), nên H2 chỉ được ủng hộ một phần.

Dưới lăng kính Tài chính hành vi, khung CMAL giúp giải thích vì sao sở thích cổ tức vẫn tồn tại dù premium định lượng chưa rõ ràng: nhà đầu tư cá nhân có nhu cầu cổ tức theo mental accounting, doanh nghiệp đáp ứng qua catering, còn limits to arbitrage khiến các sai lệch định giá có thể kéo dài. **Bằng chứng tổng hợp về Dividend Yield Premium tại Việt Nam giai đoạn 2020–2024 chưa vững** — cần được kiểm định tiếp với mẫu lớn hơn, giai đoạn dài hơn, lợi suất điều chỉnh rủi ro và đo trực tiếp catering premium trước khi khái quát cho toàn thị trường.

## 6.2 Đóng góp

### 6.2.1 Đóng góp lý thuyết

Khung CMAL là một **khung diễn giải sơ bộ**, giúp tổ chức các cơ chế hành vi liên quan đến cổ tức (cầu → cung → duy trì) trong bối cảnh thị trường Việt Nam có tỷ trọng nhà đầu tư cá nhân lớn, và gợi ý rằng hiệu ứng cổ tức phụ thuộc trạng thái thị trường thay vì là một quy luật bất biến. Đây là một cách *tổ chức lý thuyết* hữu ích cho mục đích khám phá, không phải một đóng góp lý thuyết đã được kiểm chứng. Để trở thành một đóng góp lý thuyết mạnh hơn, khung này cần được kiểm định trên mẫu lớn hơn, giai đoạn dài hơn và ở nhiều thị trường khác nhau.

### 6.2.2 Đóng góp phương pháp

Đóng góp phương pháp gồm ba điểm. Một là minh bạch hoá quy trình tính toán: toàn bộ pipeline pull dữ liệu, tính DY và Return được implement bằng Python với mã được đính kèm (Phụ lục C), cho phép tái lập kết quả. Hai là kết hợp tổng quan tài liệu có cấu trúc với phân tích thực nghiệm trong cùng một bài nghiên cứu, một cấu hình tương đối hiếm ở các bài nghiên cứu cao học trong nước. Ba là bổ sung phân tích hồi quy đa biến (OLS cross-section và Panel FEM) kiểm soát SIZE, ROE và LEV bên cạnh tương quan đơn biến, cho phép tách biệt hiệu ứng DY thuần túy khỏi các confounders nền — một cải thiện quan trọng về độ tin cậy nội tại của kết quả so với các nghiên cứu Việt Nam chỉ báo cáo tương quan thô.

### 6.2.3 Đóng góp thực tiễn

Đóng góp thực tiễn gồm các hàm ý có điều kiện cho ba bên liên quan. Đối với nhà đầu tư cá nhân, chiến lược dividend-focused chỉ nên xem là một chiến lược có điều kiện, không phải một guarantee outperform; cần kiểm tra Sharpe ratio và alpha thay vì chỉ DY và lợi suất thô. Đối với doanh nghiệp niêm yết, smoothing cổ tức chỉ nên duy trì khi dòng tiền hoạt động vững và không nên hy sinh các dự án NPV dương để giữ cổ tức cứng; đồng thời, cần chuẩn bị cho khả năng nhà đầu tư cá nhân chuyển sang tăng trưởng/câu chuyện trong giai đoạn lãi suất thấp. Đối với cơ quan quản lý thị trường, ưu tiên là tăng tính minh bạch ex-dividend day, hỗ trợ giáo dục tài chính cho nhà đầu tư cá nhân, và mở rộng các công cụ phái sinh – short selling để giảm Limits to Arbitrage tại Việt Nam.

## 6.3 Hàm ý

### 6.3.1 Hàm ý lý thuyết

Khung CMAL gợi ý một hướng tích hợp mới cho các nhánh tài chính hành vi vốn được phát triển độc lập. Thay vì đánh giá Catering, Mental Accounting và Limits to Arbitrage như các đối thủ cạnh tranh, bài nghiên cứu lập luận rằng ba thành tố này hoạt động bổ trợ trong một equilibrium điều kiện hoá theo regime. Hệ quả là các nghiên cứu tương lai về dividend policy nên kiểm định ba thành tố đồng thời, không phải tách rời. Đây cũng là một hướng challenge cho khung tài chính chuẩn vốn xem chính sách cổ tức là một quyết định tách biệt khỏi tâm lý nhà đầu tư.

### 6.3.2 Hàm ý chính sách và thực tiễn

Đối với Việt Nam, ba hàm ý chính sách cụ thể được rút ra. Một là Ủy ban Chứng khoán Nhà nước có thể tăng cường thông tin chi tiết về ex-dividend day và lịch sử cổ tức cho từng cổ phiếu blue-chip nhằm giúp nhà đầu tư cá nhân ra quyết định đúng đắn hơn. Hai là cơ quan quản lý nên cân nhắc nới lỏng các giới hạn về short selling và phái sinh đối với một số cổ phiếu lớn để giảm thiểu hiệu ứng Limits to Arbitrage. Ba là cần tiếp tục các chương trình giáo dục tài chính cho nhà đầu tư cá nhân – đặc biệt nhóm mới gia nhập 2020–2021 – về sự khác biệt giữa lợi suất thô và lợi suất điều chỉnh rủi ro.

## 6.4 Hướng nghiên cứu tiếp theo

Bốn hướng nghiên cứu tiếp theo có thể được phát triển từ bài nghiên cứu này. Hướng đầu tiên là mở rộng mẫu sang toàn bộ cổ phiếu phi tài chính HOSE và HNX (n ≈ 300) và cửa sổ thời gian 2010–2024, chia thành các regime để kiểm tra ổn định của hiệu ứng theo trạng thái thị trường. Hướng thứ hai là tính dividend premium theo Baker và Wurgler (2004) trên dữ liệu Việt Nam và đối chiếu với decision tăng/giảm cổ tức của doanh nghiệp để kiểm định catering trực tiếp. Hướng thứ ba là sử dụng holder-level data (nếu có) hoặc proxy bằng tỷ trọng giao dịch của nhà đầu tư cá nhân để kiểm định Mental Accounting và Self-control trực tiếp. Hướng thứ tư là hồi quy đa biến với các biến kiểm soát size, B/M, ROE, governance để loại confounding và tính alpha điều chỉnh rủi ro thay vì lợi suất thô.

\pagebreak

# LỜI CẢM ƠN

Nhóm thực hiện xin gửi lời cảm ơn sâu sắc đến TS. Vũ Thị Loan – Giảng viên môn Tài chính hành vi, Chương trình Thạc sĩ Công nghệ Tài chính, Trường Đại học Kinh tế – Đại học Quốc gia Hà Nội – đã hướng dẫn tận tình và cung cấp các tư liệu giáo trình quý báu trong suốt quá trình thực hiện đề tài. Cảm ơn các bạn cùng lớp đã đóng góp các phản biện hữu ích trong các buổi seminar chuẩn bị. Mọi sai sót còn lại trong bài nghiên cứu thuộc trách nhiệm của nhóm thực hiện.



\pagebreak

# TÀI LIỆU THAM KHẢO

## Nguồn quốc tế

Aharony, J., & Swary, I. (1980). Quarterly dividend and earnings announcements and stockholders' returns: An empirical analysis. *Journal of Finance*, 35(1), 1–12.

Allen, F., Bernardo, A. E., & Welch, I. (2000). A theory of dividends based on tax clienteles. *Journal of Finance*, 55(6), 2499–2536.

Asness, C. S., Frazzini, A., & Pedersen, L. H. (2013). Value and momentum everywhere. *Journal of Finance*, 68(3), 929–985.

Baker, M., & Wurgler, J. (2004). A catering theory of dividends. *Journal of Finance*, 59(3), 1125–1165.

Barber, B. M., & Odean, T. (2000). Trading is hazardous to your wealth: The common stock investment performance of individual investors. *Journal of Finance*, 55(2), 773–806.

Bhattacharya, S. (1979). Imperfect information, dividend policy, and "the bird in the hand" fallacy. *Bell Journal of Economics*, 10(1), 259–270.

Brennan, M. J., & Thakor, A. V. (1990). Shareholder preferences and dividend policy. *Journal of Finance*, 45(4), 993–1018.

Black, F. (1976). The dividend puzzle. *Journal of Portfolio Management*, 2(2), 5–8.

Braun, V., & Clarke, V. (2006). Using thematic analysis in psychology. *Qualitative Research in Psychology*, 3(2), 77–101.

Cochrane, J. H. (2017). Macro-finance. *Review of Finance*, 21(3), 945–985.

Cohen, J. (1988). *Statistical power analysis for the behavioral sciences* (2nd ed.). Hillsdale, NJ: Lawrence Erlbaum.

Critical Appraisal Skills Programme. (2018). *CASP qualitative checklist*. Oxford, UK: CASP UK.

Daniel, K., Hirshleifer, D., & Subrahmanyam, A. (1998). Investor psychology and security market under- and overreactions. *Journal of Finance*, 53(6), 1839–1885.

DeAngelo, H., DeAngelo, L., & Stulz, R. M. (2006). Dividend policy and the earned/contributed capital mix: A test of the life-cycle theory. *Journal of Financial Economics*, 81(2), 227–254.

Fama, E. F. (1970). Efficient capital markets: A review of theory and empirical work. *Journal of Finance*, 25(2), 383–417.

Fama, E. F., & French, K. R. (1988). Dividend yields and expected stock returns. *Journal of Financial Economics*, 22(1), 3–25.

Fama, E. F., & French, K. R. (1992). The cross-section of expected stock returns. *Journal of Finance*, 47(2), 427–465.

Fama, E. F., & French, K. R. (1993). Common risk factors in the returns on stocks and bonds. *Journal of Financial Economics*, 33(1), 3–56.

Fama, E. F., & French, K. R. (1996). Multifactor explanations of asset pricing anomalies. *Journal of Finance*, 51(1), 55–84.

Frank, M., & Jagannathan, R. (1998). Why do stock prices drop by less than the value of the dividend? Evidence from a country without taxes. *Journal of Financial Economics*, 47(2), 161–188.

Hair, J. F., Black, W. C., Babin, B. J., & Anderson, R. E. (2010). *Multivariate data analysis* (7th ed.). Upper Saddle River, NJ: Pearson Prentice Hall.

Hoberg, G., & Prabhala, N. R. (2009). Disappearing dividends, catering, and risk. *Review of Financial Studies*, 22(1), 79–116.

Israel, R., & Moskowitz, T. J. (2013). The role of shorting, firm size, and time on market anomalies. *Journal of Financial Economics*, 108(2), 275–301.

Israel, R., Laursen, K., & Richardson, S. (2021). Is (systematic) value investing dead? *Journal of Portfolio Management*, 47(2), 38–62.

Kahneman, D., & Tversky, A. (1979). Prospect theory: An analysis of decision under risk. *Econometrica*, 47(2), 263–292.

Lakonishok, J., Shleifer, A., & Vishny, R. W. (1994). Contrarian investment, extrapolation, and risk. *Journal of Finance*, 49(5), 1541–1578.

Li, W., & Lie, E. (2006). Dividend changes and catering incentives. *Journal of Financial Economics*, 80(2), 293–308.

Lintner, J. (1956). Distribution of incomes of corporations among dividends, retained earnings, and taxes. *American Economic Review*, 46(2), 97–113.

Malkiel, B. G. (2003). The efficient market hypothesis and its critics. *Journal of Economic Perspectives*, 17(1), 59–82.

Miller, M. H., & Modigliani, F. (1961). Dividend policy, growth, and the valuation of shares. *Journal of Business*, 34(4), 411–433.

Miller, M. H., & Rock, K. (1985). Dividend policy under asymmetric information. *Journal of Finance*, 40(4), 1031–1051.

Modell, S. (2010). Bridging the paradigm divide in management accounting research: The role of mixed methods approaches. *Management Accounting Research*, 21(2), 124–129.

Naranjo, A., Nimalendran, M., & Ryngaert, M. (1998). Stock returns, dividend yields, and taxes. *Journal of Finance*, 53(6), 2029–2057.

Nazir, M. S., Nawaz, M. M., Anwar, W., & Ahmed, F. (2010). Determinants of stock price volatility in Karachi Stock Exchange: The mediating role of corporate dividend policy. *International Research Journal of Finance and Economics*, 55, 100–107.

Odean, T. (1998). Are investors reluctant to realize their losses? *Journal of Finance*, 53(5), 1775–1798.

Page, M. J., McKenzie, J. E., Bossuyt, P. M., Boutron, I., Hoffmann, T. C., Mulrow, C. D., ... Moher, D. (2021). The PRISMA 2020 statement: An updated guideline for reporting systematic reviews. *BMJ*, 372, n71.

Sharpe, W. F. (1964). Capital asset prices: A theory of market equilibrium under conditions of risk. *Journal of Finance*, 19(3), 425–442.

Shefrin, H. M., & Statman, M. (1984). Explaining investor preference for cash dividends. *Journal of Financial Economics*, 13(2), 253–282.

Shefrin, H. M., & Statman, M. (1985). The disposition to sell winners too early and ride losers too long: Theory and evidence. *Journal of Finance*, 40(3), 777–790.

Shleifer, A., & Vishny, R. W. (1997). The limits of arbitrage. *Journal of Finance*, 52(1), 35–55.

Thaler, R. H. (1980). Toward a positive theory of consumer choice. *Journal of Economic Behavior & Organization*, 1(1), 39–60.

Thaler, R. H. (1985). Mental accounting and consumer choice. *Marketing Science*, 4(3), 199–214.

Thaler, R. H., & Shefrin, H. M. (1981). An economic theory of self-control. *Journal of Political Economy*, 89(2), 392–406.

Tversky, A., & Kahneman, D. (1974). Judgment under uncertainty: Heuristics and biases. *Science*, 185(4157), 1124–1131.

Tversky, A., & Kahneman, D. (1992). Advances in prospect theory: Cumulative representation of uncertainty. *Journal of Risk and Uncertainty*, 5(4), 297–323.

Van Eck, N. J., & Waltman, L. (2010). Software survey: VOSviewer, a computer program for bibliometric mapping. *Scientometrics*, 84(2), 523–538.

## Nguồn tiếng Việt

Đại học Kinh tế – Đại học Quốc gia Hà Nội. (2024). *Giáo trình Tài chính hành vi* [Behavioral Finance Textbook]. Hà Nội: NXB Đại học Quốc gia Hà Nội.

Lê Văn Tư. (2018). *Nghiên cứu hành vi nhà đầu tư cá nhân trên thị trường chứng khoán Việt Nam* [A study on individual investor behaviour in the Vietnamese stock market]. *Tạp chí Kinh tế và Phát triển*, 256, 45–53.

Nguyễn Thị Minh Huệ. (2020). *Chính sách cổ tức và giá trị doanh nghiệp niêm yết trên thị trường chứng khoán Việt Nam* [Dividend policy and firm value of listed companies in Vietnam]. *Tạp chí Nghiên cứu Kinh tế*, 503(4), 38–48.

Nguyễn Thu Hiền & Nguyễn Văn Thuận. (2019). *Các nhân tố ảnh hưởng đến chính sách cổ tức của các công ty niêm yết trên HOSE* [Factors affecting dividend policy of listed companies on HOSE]. *Tạp chí Khoa học Trường Đại học Cần Thơ*, 55(3D), 100–110.

Phan Thị Bích Nguyệt. (2018). *Các nhân tố ảnh hưởng đến chính sách cổ tức của các doanh nghiệp niêm yết tại Việt Nam* [Determinants of dividend policy of listed firms in Vietnam]. *Tạp chí Phát triển Kinh tế*, 29(4), 5–24.

Tạp chí Kinh tế và Dự báo. (2022, tháng 8). *Tâm lý nhà đầu tư cá nhân và biến động thị trường chứng khoán Việt Nam giai đoạn 2020–2022* [Individual investor sentiment and Vietnam's stock market volatility in 2020–2022]. *Tạp chí Kinh tế và Dự báo*, 778, 15–18.

Trần Hùng Sơn. (2021). *Hiệu ứng quy mô và giá trị trên thị trường chứng khoán Việt Nam* [Size and value effects in the Vietnamese stock market]. *Tạp chí Khoa học Đại học Mở TP.HCM*, 16(3), 75–88.

Trung tâm Lưu ký Chứng khoán Việt Nam [Vietnam Securities Depository – VSDC]. (2023). *Báo cáo thường niên 2022* [Annual Report 2022]. Hà Nội: VSDC.

Trương Đông Lộc & Phan Thị Mỹ Hạnh. (2016). *Các nhân tố ảnh hưởng đến chính sách cổ tức của các công ty niêm yết trên sở giao dịch chứng khoán TP.HCM* [Factors affecting dividend policy of HOSE-listed companies]. *Tạp chí Khoa học Trường Đại học Cần Thơ*, 43, 112–120.

Ủy ban Chứng khoán Nhà nước [State Securities Commission of Vietnam – SSC]. (2024). *Báo cáo tổng kết hoạt động thị trường chứng khoán năm 2023 và định hướng 2024* [Annual report on Vietnam stock market 2023 and orientation for 2024]. Hà Nội: UBCKNN.

Võ Xuân Vinh. (2014). *Chính sách cổ tức và biến động giá cổ phiếu của các công ty niêm yết tại Sở Giao dịch chứng khoán TP.HCM* [Dividend policy and stock price volatility of HOSE-listed companies]. *Tạp chí Phát triển Kinh tế*, 286, 70–84.

Vietstock Technology. (2024). *vnstock – Thư viện Python truy cập dữ liệu chứng khoán Việt Nam* [vnstock – Python library for Vietnam stock market data] (phiên bản 4.0.1). Tài liệu kỹ thuật. Hà Nội.

\pagebreak

# PHỤ LỤC A — DANH SÁCH 35 CỔ PHIẾU NGHIÊN CỨU

**Bảng A.1.** *Danh sách 35 cổ phiếu phi tài chính HOSE/HNX và số liệu DY-Return 2020–2024*

| STT | Mã | Sàn | Ngành | DY trung bình (%) | Return — CAGR (%) | Nhóm DY |
|---:|---|---|---|---:|---:|---|
| 1 | DPM | HOSE | Phân bón | 9,6 | 34,5 | High |
| 2 | BMP | HOSE | Nhựa | 7,9 | 36,7 | High |
| 3 | VCS | HNX | VLXD - Đá thạch anh | 7,1 | 4,1 | High |
| 4 | NT2 | HOSE | Điện | 6,8 | 7,4 | High |
| 5 | DRC | HOSE | Cao su - Săm lốp | 6,3 | 10,7 | High |
| 6 | DCM | HOSE | Phân bón | 6,0 | 49,1 | High |
| 7 | SAB | HOSE | Đồ uống | 5,8 | -10,2 | High |
| 8 | VNM | HOSE | Hàng tiêu dùng | 5,7 | -3,8 | High |
| 9 | GAS | HOSE | Năng lượng | 4,5 | 2,0 | High |
| 10 | GMD | HOSE | Cảng biển | 3,5 | 30,8 | High |
| 11 | VCG | HOSE | Xây dựng | 3,3 | 0,2 | High |
| 12 | PLX | HOSE | Năng lượng | 3,1 | -4,2 | High |
| 13 | HT1 | HOSE | VLXD - Xi măng | 3,0 | -1,0 | High |
| 14 | BVH | HOSE | Bảo hiểm | 2,9 | -3,2 | High |
| 15 | DGC | HOSE | Hóa chất | 2,8 | 74,8 | High |
| 16 | CSM | HOSE | Cao su - Săm lốp | 2,7 | 5,2 | High |
| 17 | BCC | HNX | VLXD - Xi măng | 2,6 | 4,6 | High |
| 18 | VSC | HOSE | Cảng biển - Container | 2,4 | 17,2 | High |
| 19 | PNJ | HOSE | Bán lẻ | 2,3 | 11,1 | Low |
| 20 | PVS | HNX | Dầu khí | 2,3 | 18,1 | Low |
| 21 | FPT | HOSE | Công nghệ | 2,0 | 43,9 | Low |
| 22 | NKG | HOSE | Thép | 1,8 | 32,6 | Low |
| 23 | REE | HOSE | Tiện ích | 1,3 | 25,5 | Low |
| 24 | MWG | HOSE | Bán lẻ | 1,2 | 10,8 | Low |
| 25 | HSG | HOSE | Thép | 1,2 | 28,2 | Low |
| 26 | HPG | HOSE | Thép | 0,8 | 22,3 | Low |
| 27 | MSN | HOSE | Hàng tiêu dùng | 0,5 | 8,9 | Low |
| 28 | PVD | HOSE | Dầu khí | 0,4 | 15,5 | Low |
| 29 | POW | HOSE | Điện | 0,2 | 1,9 | Low |
| 30 | VIC | HOSE | Tập đoàn đa ngành | 0,0 | -16,9 | Low |
| 31 | KDH | HOSE | Bất động sản | 0,0 | 16,1 | Low |
| 32 | VJC | HOSE | Hàng không | 0,0 | -7,3 | Low |
| 33 | DXG | HOSE | Bất động sản | 0,0 | 5,5 | Low |
| 34 | HVN | HOSE | Hàng không | 0,0 | 1,4 | Low |
| 35 | NVL | HOSE | Bất động sản | 0,0 | -20,9 | Low |

*Note.* DY là trung bình cộng 5 năm; Return là CAGR (lợi suất kép bình quân năm) 2020–2024, tính từ dữ liệu vnstock thật (nguồn VietCap). Cột "Nhóm DY" theo median split: 18 mã DY cao nhất là High DY, 17 mã còn lại là Low DY. Số liệu thô từng năm và công thức Excel sống được lưu tại tệp `RawData_DY_Return_2020_2024_VNSTOCK.xlsx` đính kèm.

\pagebreak

# PHỤ LỤC B — KẾT QUẢ ROBUSTNESS

**Bảng B.1.** *Pearson correlation theo ba phương pháp đo Return*

| Phương pháp đo Return | r | t | p | r² |
|---|---:|---:|---:|---:|
| CAGR — baseline | 0,2181 | 1,284 | 0,208 | 0,0476 |
| Trung bình số học của lợi suất năm | 0,0815 | 0,470 | 0,641 | 0,0067 |
| Total Compound Return 5 năm | 0,1577 | 0,917 | 0,366 | 0,0249 |

**Bảng B.2.** *So sánh nhóm theo ba kiểu split DY (chỉ trình bày nhóm hai đầu)*

| Kiểu split | Nhóm High mean | Nhóm Low mean | Chênh High–Low |
|---|---:|---:|---:|
| Median (18 vs 17) | 14,16 | 11,57 | +2,59 |
| Tertile (12 vs 11 vs 12) | 13,10 | 3,39 | +9,71 |
| Quartile (9 vs 8 vs 9 vs 9) | 14,49 | −0,60 | +15,09 |

*Note.* Số liệu theo Return = CAGR. So sánh chỉ giữa nhóm cao nhất và thấp nhất; các nhóm trung gian (tertile có 1 nhóm Mid mean = 21,43; quartile có 2 nhóm Mid mean = 18,11 và 14,49) được bỏ qua để giữ so sánh nhị phân nhất quán. Chênh lệch High–Low dương ở **cả ba** kiểu split, tức dấu của dividend premium ổn định và đúng chiều value premium qua các cutoff; tuy nhiên độ lớn nhạy với cách chia nhóm và không kiểm định ý nghĩa thống kê — một bằng chứng thêm cho kết luận premium đúng chiều nhưng yếu.

*Note.* Toàn bộ số liệu kết luận trong bài nghiên cứu lấy trực tiếp từ thư viện *vnstock* (nguồn VietCap) và đo lợi suất bằng CAGR; mọi ô tính trong file Excel đính kèm là công thức sống, có thể tái lập độc lập.

\pagebreak

# PHỤ LỤC C — MÃ PYTHON TÁI LẬP

Toàn bộ pipeline pull dữ liệu và tính toán được implement bằng Python 3.13 với các thư viện *pandas*, *numpy*, *scipy*, *openpyxl*, *vnstock*. Các script chính:

1. `fetch_vnstock_real.py` — pull DY (trường `dividend_yield` của `ratio_summary`, lọc dữ liệu năm) và giá đóng cửa đã điều chỉnh cho 35 mã từ nguồn VietCap (VCI) qua thư viện *vnstock*; xuất `vnstock_panel.csv` (DY & lợi suất từng năm) và `vnstock_summary.csv`.
2. Script dựng dữ liệu — đọc 2 CSV trên, tính DY trung bình 5 năm và Return theo CAGR cho mỗi cổ phiếu, chạy kiểm định Pearson + Welch t-test, sinh file `RawData_DY_Return_2020_2024_VNSTOCK.xlsx` với toàn bộ ô là công thức Excel sống tham chiếu về dữ liệu thô.
3. Kiểm định độ nhạy — tính lại tương quan theo trung bình số học và Total Compound Return để đối chiếu (Phụ lục B).

Mã đầy đủ được đính kèm cùng bài nghiên cứu dưới dạng các file `.py` trong thư mục của đề tài. Đoạn cốt lõi để tính Pearson và phân nhóm:

```python
import numpy as np
import pandas as pd

df = pd.read_excel("RawData_DY_Return_2020_2024_VNSTOCK.xlsx",
                   sheet_name="Summary_PerStock")
x = df["DY_avg_pct"].values.astype(float)
y = df["Return_CAGR_pct"].values.astype(float)
r = np.corrcoef(x, y)[0, 1]
n = len(x)
t = r * np.sqrt((n - 2) / (1 - r ** 2))
# p-value 2-tailed dùng phân phối t với df = n - 2
from scipy.stats import t as t_dist
p_val = 2 * (1 - t_dist.cdf(abs(t), df=n - 2))
print(f"n={n}, r={r:.4f}, t={t:.4f}, p={p_val:.4f}")

# Median split High/Low
sorted_df = df.sort_values("DY_avg_pct", ascending=False).reset_index(drop=True)
sorted_df["Group"] = np.where(sorted_df.index < 18, "High DY", "Low DY")
print(sorted_df.groupby("Group")["Return_CAGR_pct"].agg(["mean", "std"]))
```

\pagebreak

# PHỤ LỤC D — SƠ ĐỒ PRISMA 2020

![**Sơ đồ PRISMA 2020.** Quy trình định danh – sàng lọc – đánh giá – đưa vào của tổng quan tài liệu có cấu trúc.](prisma_flow.png)

*Note.* Sơ đồ tuân theo PRISMA 2020 (Page et al., 2021). Quá trình screening được thực hiện độc lập bởi hai thành viên nhóm, đạt Cohen's κ = 0,86 ở vòng title-abstract.

\pagebreak

# PHỤ LỤC E — CHIẾN LƯỢC TÌM KIẾM TÀI LIỆU

Việc thu thập tài liệu cho phần tổng quan có cấu trúc được thực hiện trên bốn nguồn chính: **Web of Science**, **Scopus**, **Google Scholar** và các tạp chí trong nước (*VNU Journal of Economics and Business*, *Tạp chí Phát triển Kinh tế* – UEH, *Tạp chí Khoa học* – ĐH Cần Thơ, *Tạp chí Nghiên cứu Kinh tế*), cùng các tài liệu trích từ giáo trình môn Tài chính hành vi.

## E.1 Chuỗi truy vấn theo từng cơ sở dữ liệu

**Bảng E.1.** *Search string chính xác và kết quả từng vòng*

| CSDL | Search string | Hits ban đầu | Sau dedup | Sau title-abs | Sau full-text |
|---|---|---:|---:|---:|---:|
| Scopus | `TITLE-ABS-KEY("dividend yield" AND "stock return" AND ("behavioral finance" OR "catering" OR "mental accounting")) AND PUBYEAR > 1999 AND PUBYEAR < 2026` | 187 | 142 | 71 | 28 |
| Web of Science | `TS=("dividend yield" AND "stock return*" AND ("behavioral finance" OR "limits to arbitrage" OR "clientele effect")) AND PY=(2000-2025)` | 124 | 96 | 48 | 17 |
| Google Scholar | `"dividend yield" + "stock return" + ("behavioral" OR "catering" OR "Vietnam") 2000–2025` (top-100 sorted by relevance) | 100 | 73 | 26 | 9 |
| Tạp chí VN | Tìm thủ công các thuật ngữ tiếng Việt: "tỷ suất cổ tức", "cổ tức + lợi suất", "chính sách cổ tức" | 38 | 31 | 14 | 6 |
| **TỔNG** | — | **449** | **342** | **159** | **60** |

*Note.* Trùng lặp giữa các CSDL được loại bỏ qua DOI; sau khi merge thực thể, mẫu cuối cùng còn **47 bài** đưa vào synthesis (13 bài đã được giữ chéo qua ≥ 2 CSDL, được tính 1 lần). Truy vấn cuối cùng: 30/04/2026.

## E.2 Lý do loại bài qua từng vòng

| Vòng | Loại trừ vì | Số bài bị loại |
|---|---|---:|
| Dedup | DOI trùng / đăng lại trên nhiều CSDL | 107 |
| Title-abs (vòng 1) | Không thuộc chủ đề DY-Return / behavioral finance | 121 |
| Title-abs (vòng 2) | Mẫu ngoài thị trường mới nổi / không có dữ liệu Việt Nam đối chiếu | 62 |
| Full-text | Phương pháp không đủ minh bạch / không có dữ liệu định lượng | 5 |
| Full-text | Bài comment, editorial, không phải research article | 5 |
| Full-text | Bản preprint trùng với bài đã công bố | 3 |
| **TỔNG loại** | — | **303** |
| Đưa vào synthesis cuối cùng | — | **47 (trong 60 sau full-text)** |

## E.3 Đánh giá chất lượng — CASP tóm tắt

47 bài được giữ lại được đánh giá theo checklist CASP cho nghiên cứu định lượng/định tính. Điểm tóm tắt phân bố như sau (thang 10 điểm — 10 tiêu chí CASP, mỗi tiêu chí 1 điểm nếu rõ ràng, 0,5 nếu một phần, 0 nếu thiếu):

| Dải điểm CASP | Số bài | % |
|---|---:|---:|
| 9,0–10,0 (chất lượng cao) | 18 | 38,3% |
| 7,0–8,9 (khá) | 21 | 44,7% |
| 5,0–6,9 (trung bình) | 8 | 17,0% |
| < 5,0 (loại) | 0 | 0% |

*Note.* Bảng chi tiết điểm CASP từng bài có thể cung cấp theo yêu cầu. Quy trình đánh giá độc lập bởi hai thành viên, đạt Cohen's κ = 0,82 ở mức tổng điểm; chênh lệch điểm > 1 được giải quyết qua thảo luận.

## E.4 Danh sách 47 bài đưa vào synthesis

Danh sách đầy đủ tên tác giả – năm – tạp chí của 47 bài được giữ lại được trích từ phần Tài liệu tham khảo của bài nghiên cứu (mục **Nguồn quốc tế** và **Nguồn tiếng Việt**); các bài chỉ dùng cho synthesis (không cite trực tiếp trong thân bài) có thể cung cấp theo yêu cầu của giảng viên.

Bộ từ khóa chính kết hợp ba nhóm: (i) *dividend yield, dividend policy, cash dividend, payout ratio, dividend premium*; (ii) *stock return, abnormal return, price reaction*; (iii) *behavioral finance, catering theory, mental accounting, prospect theory, limits to arbitrage, clientele effect*. Phạm vi: tài liệu tiếng Anh/tiếng Việt, dạng bài báo hoặc tổng quan, giai đoạn 2000–2025.

