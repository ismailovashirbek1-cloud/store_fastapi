from mysite.database.models import UserProfile, Category, Product, Review, RefreshToken, SubCategory, ProductImage
from sqladmin import ModelView

class UserProfileAdmin(ModelView, model=UserProfile):
    column_list = [UserProfile.first_name, UserProfile.last_name]

class CategoryAdmin(ModelView, model=Category):
    column_list = [Category.id, Category.category_name]

class ProductAdmin(ModelView, model=Product):
    column_list = [Product.product_name]

class ReviewAdmin(ModelView, model=Review):
    column_list = [Review.id, Review.user_id]

class RefreshTokenAdmin(ModelView, model=RefreshToken):
    column_list = [RefreshToken.id, RefreshToken.user_id]

class SubCategoryAdmin(ModelView, model=SubCategory):
    column_list = [SubCategory.id, SubCategory.category_id, SubCategory.sub_category_name]

class ProductImageAdmin(ModelView, model=ProductImage):
    column_list = [ProductImage.id, ProductImage.product_id]