---
type: concept
tags:
- type/concept
sources:
- 2026-11-30_arxiv_260512978_Useful_Memories_Become_Faulty_
updated: '2026-12-06'
status: draft
source_count: 1
aliases:
- Lỗi Hợp Nhất Bộ Nhớ Agent
- Memory Collapse in LLM Agents
summary: "Phân tích hiện tượng suy giảm, hư hỏng và sụp đổ bộ nhớ hợp nhất do quá trình viết lại lặp lại trong các hệ thống agentic-memory."
---

# Agentic Memory and Consolidation Failure

Phân tích hiện tượng suy giảm, hư hỏng và sụp đổ của bộ nhớ hợp nhất trong các hệ thống agentic-memory do quá trình viết lại lặp lại (iterative consolidation), cùng các cơ chế và phương án giảm thiểu.

## Tổng quan về Bộ nhớ Hợp nhất và Hiện tượng Suy giảm

Các hệ thống agentic-memory sử dụng LLM để chắt lọc các quỹ đạo (trajectories) thành một trừu tượng văn bản của kỹ năng đã học, lưu trữ trong bộ nhớ bền vững và tinh chỉnh khi gặp các vấn đề liên quan. Tuy nhiên, bộ nhớ hợp nhất (consolidated memories) do các LLM hiện nay tạo ra thường bị lỗi ngay cả khi được rút ra từ những trải nghiệm hữu ích. Tiện ích của bộ nhớ hợp nhất ban đầu tăng lên, sau đó suy giảm và có thể thấp hơn cả mức cơ sở không có bộ nhớ (no-memory baseline). 

Cụ thể, tiện ích của bộ nhớ trừu tượng (abstracted-memory utility) không đơn điệu theo các lần cập nhật, tăng lên lúc đầu và sau đó giảm xuống dưới mức cơ sở không có bộ nhớ (no-memory baseline) khi các bản cập nhật tích lũy. Hơn nữa, một bộ nhớ chất lượng cao ban đầu không ổn định dưới quá trình củng cố liên tục. Hiện tượng suy giảm bộ nhớ này xảy ra trên nhiều framework (LangMem, [[Mem0]], ProPlay, ACE, AWM, Letta, Dynamic Cheatsheet), backbone ([[GPT-5]].4-mini, Claude Sonnet 5) và môi trường (AppWorld, WebShop, ScienceWorld).

## Cơ chế Gây Lỗi Bộ Nhớ và Xói mòn Nội dung

Bước hợp nhất bộ nhớ là một quá trình viết lại gây mất mát (lossy rewrite), làm mất chi tiết hữu ích, đưa vào các quy tắc giả mạo và khiến các trừu tượng hóa bị sai lệch so với cấu trúc tác vụ. Ba cơ chế gây lỗi bộ nhớ bao gồm: 
1. Nhóm sai các trải nghiệm trước khi trừu tượng hóa.
2. Loại bỏ các điều kiện áp dụng của bài học dẫn đến tổng quát hóa quá mức.
3. Quá khớp với luồng đầu vào hẹp.

Thông tin trong các trải nghiệm bị mờ dần qua các lần cập nhật LLM lặp lại thay vì được tinh lọc. Quá trình iterative consolidation gây ra hiện tượng hiệu suất đạt đỉnh sớm sau đó suy giảm dần về chất lượng nội dung cho đến stage 200. Sự xói mòn của bộ nhớ xảy ra ở chất lượng nội dung thay vì số lượng item vì kích thước bộ nhớ luôn được giới hạn trong khoảng 38–50 items. Tại stage 200, các item trong bộ nhớ bị sụp đổ thành một số ít các template chồng chéo nhau.

Các item bộ nhớ vô dụng có hai chế độ thất bại là overgeneralized (quá tổng quát) và overspecified (quá chi tiết), cả hai đều tiêu tốn băng thông truy xuất mà không làm thay đổi phân phối hành động. Ví dụ, trong ExpeL, bộ đếm vote theo dõi khối lượng chỉnh sửa slot (edit-volume) thay vì chất lượng nội dung hiện tại do không được reset khi thao tác EDIT thay thế khái niệm cũ. Hiện tượng collapsed by accretion xảy ra khi consolidator lưu trữ các bản trình bày dư thừa của cùng một template mà không giới thiệu thêm mẫu luồng điều khiển (control-flow pattern) hoặc tiêu chí dừng (stop criterion) mới.

## Động lực Cập nhật và Tác động đến [[ARC-AGI Stream]]

Cùng một tập hợp các quỹ đạo có thể tạo ra các bộ nhớ khác nhau tùy thuộc vào thứ tự và cách nhóm các bản cập nhật, chẳng hạn như giữa Static-All và Stream. Việc cập nhật trên một tác vụ có thể ghi đè lên bộ nhớ của một tác vụ khác. Luồng dữ liệu gồm các bản sao gần giống nhau khiến bộ nhớ bị quá khớp (overfit) với các trường hợp đã thấy và khả năng tổng quát hóa kém trong cùng một tác vụ.

Sự suy giảm hiệu năng trong nghiên cứu này có liên quan nhưng khác biệt với hiện tượng quên thảm khốc ([[Catastrophic Forgetting|catastrophic forgetting]] - CF). Trong [[ARC-AGI Stream]], sự suy giảm hiệu năng xảy ra ngay cả khi phân phối tác vụ được giữ cố định, trong đó việc hợp nhất lặp lại khiến $\sim 46\%$ các bài toán [[ARC-AGI Stream]] đã giải được trước đó trở nên không thể giải được. Việc trộn lẫn các loại tác vụ trong một batch gây ra kết quả tệ hơn so với việc tách riêng chúng. Thêm vào đó, việc hợp nhất một luồng dữ liệu theo kiểu tăng dần (incrementally) tệ hơn so với việc hợp nhất các quỹ đạo (trajectories) tương tự trong một lần thực hiện.

Sự hư hỏng bộ nhớ là sự biến dạng (distortion) chứ không phải là sự mất mát (loss), biểu hiện qua việc gộp các họ tác vụ, quá tổng quát hóa các quy trình, hoặc tạo ra các quy trình tự tin nhưng sai. Sự thất bại là thuộc tính của việc viết lại lặp lại chứ không phải của bất kỳ pipeline tóm tắt nào, và việc hợp nhất lặp lại có thể xóa bỏ kiến thức hữu ích trên các khung công tác đa dạng, mô hình tiên tiến, bộ nhớ không giới hạn, ngữ cảnh cực lớn và tối ưu hoá prompt, do đó thất bại không do một phương pháp trừu tượng yếu, ngân sách bộ nhớ cố định, hay prompt không hiệu quả.

## Phân tích Ngữ cảnh và Các Chiến lược Giảm thiểu

Sự sụp đổ của bộ nhớ không phải là hệ quả của độ dài ngữ cảnh, vì việc đệm prompt lên $\sim 790$ K token chỉ thay đổi độ chính xác dưới $4$ điểm. Độ dài ngữ cảnh không phải là nguyên nhân gây ra sự sụp đổ hiệu năng vì ngay cả ở mức $\sim 790$ K tokens, sự sụt giảm độ chính xác là nhỏ và không có ý nghĩa thống kê. Sự suy giảm hiệu năng không đặc thù cho một phương pháp hợp nhất hay một mô hình backbone cụ thể mà xuất hiện trên nhiều framework bộ nhớ khác nhau. OpenCode cho thấy sự sụp đổ hiệu năng là đặc tính của việc ghi đè lặp lại (repeated rewriting) thay vì do bất kỳ pipeline tóm tắt cụ thể nào.

Tối ưu hóa prompt thông qua GEPA chỉ khôi phục được một phần tổn thất bằng cách hướng dẫn bộ giải không tin tưởng bộ nhớ. Do đó, để giảm thiểu lỗi trừu tượng, các phương pháp và chiến lược cần tuân thủ các nguyên tắc sau:
- Kiến trúc bộ nhớ nên cho phép lưu trữ song song bộ nhớ trừu tượng và bộ nhớ tập phim, đồng thời cho phép mô hình tự chủ trong việc giữ lại hoặc trừu tượng hóa.
- Vai trò của bộ nhớ tập phim (episodic) và hình thành lược đồ (schema-forming) không nên bị gộp chung vào một vòng lặp ghi đè duy nhất.
- Bộ nhớ agent mạnh mẽ nên coi các tình tiết thô là bằng chứng hàng đầu (first-class evidence) và kiểm soát việc hợp nhất một cách rõ ràng thay vì thực hiện sau mỗi tương tác.

## Liên quan
- [[Bộ nhớ ưu tiên episode thô (gated consolidation)]]
- [[Thoái hoá bộ nhớ khi LLM gộp liên tục]]
- [[Các kiểu hỏng của consolidation bộ nhớ]]