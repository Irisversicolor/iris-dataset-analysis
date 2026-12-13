# BÁO CÁO PHÂN TÍCH DỮ LIỆU IRIS

1. Giới thiệu

    Bộ datasets gồm 150 mẫu hoa thuộc 3 loài:
    Mỗi lớp chiếm 33,3% tổng số dữ liệu.

        Iris Setosa:       50 mẫu — 33,3%
        Iris Versicolour:  50 mẫu — 33,3%
        Iris Virginica:    50 mẫu — 33,3%
        Tổng cộng:        150 mẫu — 100%


    Mỗi mẫu bao gồm:

        Sepal length
        Sepal width
        Petal length
        Petal width

    ==> Mục tiêu của phân tích à tìm hiểu sự khác biệt giữa các loài hoa


2. Khám phá dữ liệu

    Dataset có:
        150 bản ghi
        5 cột
    Trong đó:
        4 cột số thực
        1 cột phân loại (species)
    Không phát hiện dữ liệu thiếu


3. Phân bố loài

    Mỗi loài hoa có 50 mẫu
    Dataset cân bằng giữa 3 nhóm


4. Thống kê mô tả

    Chiều dài đài hoa(sepal_length):
        Trung bình: 5.84
        Nhỏ nhất: 4.3
        Lớn nhất: 7.9


5. So sánh giữa các loài

    Petal Length tăng rõ rệt giữa 3 loài:
        Setosa < Versicolor < Virginica
    Petal Width cũng thể hiện xu hướng tương tự
    Sepal Width ít khác biệt hơn giữa các loài


6. Scatter Plot

    Biểu đồ petal_length và petal_width ho thấy:
        Setosa tách biệt hoàn toàn khỏi hai loài còn lại
        Versicolor và Virginica có một phần chồng lấn
        Petal Length tăng cùng Petal Width


7. Correlation

    Petal Length và Petal WIdth có tương quan dương rất mạnh (0.96)
    Sepal WIdth có tương quan âm nhẹ với một số đặc trưng khác
    Nhóm đặc trưng Petal chứa nhiều thông tin hơn nhóm Sepal


8. BoxPlot

    Petal Length của ba loài gần như tách biệt hoàn toàn
    Virginica có độ biến thiên lớn nhất
    Setosa có độ biến thiên nhỏ nhất
    Một số outlier xuất hiện ở Setosa và Versicolor

9. Kết luận

    Qua quá trình phân tích:
        Dataset sạch và cân bằng
        Petal Length là đặc trưng có khả năng phân biệt loài rất tốt
        Petal Width cũng mang nhiều thông tin
        Iris-setosa có thể được nhận diện dễ dàng
        Iris-versicolor và Iris-virginica có sự tương đồng hơn
        Nhóm đăch trung Petal hữu ích hơn nhóm Sepal trong việc phân loại loài hoa