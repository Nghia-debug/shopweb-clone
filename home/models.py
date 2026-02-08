from django.db import models

# Create your models here.
class Product(models.Model):
    # CharField - Tên, địa chỉ, tiêu đề. max_length xác định độ dài tối đa 
    # TextField - đoạn văn bản. Blog. mô tả
    name = models.CharField(max_length=200, verbose_name = "Tên sản phẩm")
    origin = models.CharField(max_length=50, default = "Việt Nam", verbose_name="Xuất xứ")
    # IntegerField - Lưu trữ dữ liệu số nguyên. default = 0
    price = models.IntegerField(default = 0, verbose_name = "Giá bán") # 25000000
    discount = models.IntegerField(default = 0, verbose_name = "Giảm giá %")
    sold_quantity = models.IntegerField(default = 0, verbose_name="Đã bán")

    # ImageField - lưu trữ hình ảnh. Cần có thư viện Pillow (tải tại terminal - pip install Pillow)
    image = models.ImageField(default = 0, verbose_name="Ảnh minh hoạ")

    def __str__ (self):
        return self.name