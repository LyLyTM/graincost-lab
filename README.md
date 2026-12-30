# graincost-lab

Kiểm chứng số học chính xác (phân số `Fraction`, thư viện chuẩn thuần) cấu
trúc mô hình trong abstract [arXiv:2612.45337](https://arxiv.org/abs/2612.45337)
— *When a Phonological Deficit Becomes Dyslexia: Grain Size as Cost
Minimization Across Orthographies* (Adam Y. Shavit; nộp 28/12/2026). Chỉ đọc
abstract; mô hình đồ chơi ở đây tự dựng theo cấu trúc abstract mô tả, không
phải mô hình gốc, không tái lập chứng minh gốc.

## Abstract công bố gì

- Cùng một khiếm khuyết âm vị có thể thành dyslexia ở hệ chữ này mà không ở
  hệ chữ kia; giả thuyết granularity-and-transparency được hình thức hóa
  thành chi phí người đọc tối thiểu hóa khi chọn grain size (cỡ đơn vị dùng
  để phát âm mọi từ).
- Chi phí một grain cộng **3 thành phần**: bất định phát âm, chi phí mỗi đơn
  vị lưu trữ, và chi phí mỗi link tăng theo mức độ khiếm khuyết (link nối
  hai đơn vị khi đánh vần; đơn vị càng nhỏ càng nhiều link). Đọc thất bại
  nếu mọi grain đều đắt hơn một ngưỡng.
- **4 kết quả** đúng ở mọi mức độ khiếm khuyết, ngưỡng và chi phí lưu trữ:
  (1) khiếm khuyết nặng hơn không bao giờ làm grain tối ưu nhỏ đi; (2) đọc
  được ở một hệ chữ thì đọc được ở mọi hệ rẻ hơn hoặc bằng ở mọi thành
  phần, mọi grain; (3) grain không bao giờ tối ưu thì bị một grain khác
  hoặc trung bình có trọng số của các grain (thứ người đọc không chọn
  được) trội hơn hoặc bằng ở mọi thành phần; (4) grain nguyên từ không cần
  link, nên nếu chi phí nguyên từ ≤ ngưỡng thì đọc không thất bại ở bất kỳ
  mức độ nào.
- **Ít nhất 4 dự đoán của mô hình là sai**, gồm: đơn vị nhỏ dần khi kỹ năng
  tăng (nếu mức độ giảm theo kỹ năng), và người Nhật không bao giờ dyslexic
  nếu lưu trữ kanji và đọc từ kanji nguyên khối. Tỉ lệ dyslexia công bố
  không kiểm được chênh lệch giữa các nước vì định nghĩa khác nhau.
- Bản acquisition thêm một hạng tử: khiếm khuyết nặng hơn giữ lại ít hơn
  phần tiết kiệm link của đơn vị lớn; ở các thiết lập của tác giả, người đọc
  giữ đơn vị nhỏ nhất, nhiều link khiến đọc thất bại ở mức độ đủ cao trong
  mọi hệ đã đo, kể cả tiếng Nhật. Bằng chứng công bố chưa phân định bản nào
  đúng.

Abstract không nêu: một con số thực nghiệm nào (không tỉ lệ dyslexia, không
thang mức độ khiếm khuyết, không giá trị ngưỡng/chi phí, không số hệ chữ đã
đo, không thiết lập cụ thể của bản acquisition), và ít nhất 2 trong ≥4 dự
đoán sai không được nêu tên.

## Phát hiện kiểm chứng (mô hình đồ chơi, Fraction chính xác)

1. **Link là toàn bộ cơ chế severity.** Từ 8 ký tự: grain 1/2/4/8 cho
   8/4/2/1 đơn vị và 7/3/1/0 link. Chỉ thành phần link nhân với mức độ
   khiếm khuyết, nên grain nguyên từ (0 link) có chi phí hằng số theo
   severity (đồ chơi: 8/5 ở giá link 0 lẫn 10⁶). Hệ quả hai mặt của kết quả
   4: nguyên từ ≤ ngưỡng ⇒ miễn nhiễm tuyệt đối; nguyên từ > ngưỡng ⇒
   severity đủ cao thì mọi grain có link đều vượt ngưỡng và thất bại là
   chắc chắn — không có vùng đệm.
2. **Grain tối ưu chỉ trượt một chiều.** Trên lưới 2.001 giá link, grain rẻ
   nhất đồ chơi đi g1 → g2 → g4 → nguyên từ, không bao giờ quay lui (kết quả
   1). Dự đoán sai "đơn vị nhỏ dần khi kỹ năng tăng" chính là mặt ngược của
   định lý này: mô hình buộc đơn vị lớn dần theo severity, nên nếu thực tế
   ngược lại thì hạng tử còn thiếu nằm ngoài 3 thành phần.
3. **Trần severity hữu hạn ⟺ có link.** Trần giá link còn đọc được đồ chơi
   (ngưỡng 3): g1 72/175 ≈ 0,411, g2 137/150 ≈ 0,913, g4 12/5 = 2,4, nguyên
   từ vô hạn. Grain nhỏ nhất có trần thấp nhất, nên bản acquisition giữ
   grain nhỏ nhất thì thất bại ở severity hữu hạn trong *mọi* hệ có link —
   đúng khẳng định "kể cả tiếng Nhật" của abstract, và nó chỉ cần link > 0,
   không cần số đo nào của từng hệ.
4. **Trung bình có trọng số không chọn được vẫn giết grain.** Grain đồ chơi
   (bất định 0, lưu 60, link 6) bị trung bình 50/50 của (0,0,10) và
   (0,100,0) trội hơn ở mọi thành phần, và trên lưới 101×21 cặp giá
   lưu trữ/link nó không bao giờ là grain rẻ nhất duy nhất (kết quả 3) —
   tập grain "có thể tối ưu" là bao lồi dưới của các điểm chi phí, phần còn
   lại là trang trí.
5. **4 định lý vs ≥4 dự đoán sai.** Abstract chứa đúng ba con số đếm: 3
   thành phần, 4 kết quả đúng mọi tham số, ≥4 dự đoán sai (2 nêu tên, ≥2
   không nêu). Mô hình được chứng minh chặt ở tầng cấu trúc nhưng sai ở
   tầng dự đoán ngang số định lý — và tỉ lệ dyslexia công bố không phân xử
   được vì định nghĩa khác nhau, nên cả hai bản (gốc/acquisition) đều chưa
   bị dữ liệu loại.
6. **Điều kiện Nhật là hai điều kiện AND.** "Không bao giờ dyslexic" cần
   đồng thời lưu trữ kanji *và* đọc nguyên khối (link = 0); bản acquisition
   phá đúng mắt xích thứ hai (giữ đơn vị nhỏ nhất) nên kết luận đảo ngược
   hoàn toàn mà không cần thay đổi hệ chữ.

## Chạy

```bash
python3 -m unittest discover -s tests -v
python3 benchmarks/bench.py
```

## English summary

Exact-arithmetic toy audit of the model structure in the arXiv:2612.45337
abstract: a grain's cost adds pronunciation uncertainty, per-unit storage,
and per-link cost rising with deficit severity. Verified on exact fractions:
the optimal grain only slides one way as severity grows, whole-word grains
(0 links) are severity-immune iff under threshold and otherwise guarantee
eventual failure, the smallest grain has the lowest finite severity ceiling
(so an acquisition variant stuck at small grains fails in every system with
links), and convex-average-dominated grains are never uniquely optimal. The
abstract states 3 cost parts, 4 parameter-free results, and at least 4 wrong
predictions — with no empirical numbers at all. Abstract-only; the original
proofs are not reproduced.
