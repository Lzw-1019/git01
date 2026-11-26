# 图书类：描述一本书
import json
import os

class Book:
    def __init__(self, num, name, price, author, publisher):
        self.num = num        # 图书编号
        self.name = name      # 图书名字
        self.price = price    # 价格
        self.author = author  # 作者
        self.publisher = publisher # 出版社

    def to_json(self):
        return {"num": self.num, "name" :self.name, "price":self.price, "author":self.author, "publisher":self.publisher}
    @staticmethod
    def to_book(b):
        book = Book(b["num"], b["name"], b["price"], b["author"], b["publisher"])
        return book

# 图书管理系统类：实现所有业务功能
class BookSystem:
    def __init__(self):
        self.books = []  # 保存所有图书对象，内存列表
        self.real_path = os.path.join(os.getcwd(), "books.json")
        self.load_books()
    # 打印菜单
    def show_title(self):
        print("📚📚📚📚📚📚📚📚📚📚📚📚")
        print("   1.添加图书")
        print("   2.查询图书")
        print("   3.修改图书")
        print("   4.删除图书")
        print("   5.显示所有图书")
        print("   0.退出系统")
        print("📚📚📚📚📚📚📚📚📚📚📚📚")

    # 添加图书
    def add_books(self):
        num = input("请输入图书编号:")
        # 判断编号是否重复
        for book in self.books:
            if num == book.num:
                print(f"❌{num}图书编号已存在❌")
                return
        name = input("请输入图书名字:")
        price = int(input("请输入价格:"))
        author = input("请输入作者:")
        publisher = input("请输入出版社:")
        # 创建图书对象，加入列表
        new_book = Book(num, name, price, author, publisher)
        self.books.append(new_book)
        print("✍️添加成功✅")

    # 显示所有图书
    def show_all_books(self):
        if len(self.books) == 0:
            print("❌暂无图书无法显示图书信息❌")
            return
        print("-" * 70)
        print(f"{'编号':<6}{'书名':<20}{'价格':<8}{'作者':<12}{'出版社':<16}")
        print("-" * 70)
        for book in self.books:
            print(f"{book.num:<6}{book.name:<20}{book.price:<8}{book.author:<12}{book.publisher:<16}")
        print("-" * 70)

    # 查询图书
    def find_books(self):
        if len(self.books) == 0:
            print("❌暂无图书无法查询❌")
            return
        num = input("请输入要查询的图书编号:")
        for book in self.books:
            if book.num == num:
                print("-" * 40)
                print(f"图书编号：{book.num}")
                print(f"图书名称：{book.name}")
                print(f"图书价格：{book.price}")
                print(f"图书作者：{book.author}")
                print(f"出版社：  {book.publisher}")
                print("-" * 40)
                print("🔍查询成功✅")
                return
        print("❌该图书编码不存在❌")

    # 删除图书
    def delete_books(self):
        if len(self.books) == 0:
            print("❌暂无图书无法删除图书❌")
            return
        num = input("请输入要删除的图书编号:")
        for book in self.books:
            if book.num == num:
                self.books.remove(book)
                print("🚮删除成功✅")
                return
        print("❌该图书编码不存在❌")

    # 修改图书
    def update_books(self):
        if len(self.books) == 0:
            print("❌暂无图书无法修改图书❌")
            return
        num = input("请输入要修改的图书编号:")
        for book in self.books:
            if book.num == num:
                name = input(f"原名字为[{book.name}],请重新输入图书名字:")
                book.name = name
                price = int(input(f"原价格为[{book.price}],请重新输入图书价格:"))
                book.price = price
                author = input(f"原作者为[{book.author}],请重新输入作者:")
                book.author = author
                publisher = input(f"原出版社为[{book.publisher}],请重新输入出版社:")
                book.publisher = publisher
                print("📝修改成功✅")
                return
        print("❌该图书编码不存在❌")

    # 文件更新
    def save_books(self):
        with open(self.real_path, "w", encoding="utf-8") as f:
            json.dump([book.to_json() for book in self.books], f, ensure_ascii=False, indent=4)
            # 把 Python 对象（这里是图书列表 books）写入 json 文件
            #book-->json

    # json文件保存
    def load_books(self):
        if not os.path.exists(self.real_path):
            self.books = []
            return
        with open(self.real_path, "r", encoding="utf-8") as f:
            list1 = json.load(f)
            self.books = [Book.to_book(d) for d in list1]
            # 读取 json 文件内容，自动把 json 格式 → Python 列表 / 字典，赋值给全局`books`
            # 那样books里面就有内容 进行crud操作
            #json-->book

    # 主循环
    def run(self):
        while True:
            self.show_title()
            choice = int(input("请输入操作序号:"))
            if choice == 1:
                self.add_books()
                self.save_books()
            elif choice == 2:
                self.find_books()
            elif choice == 3:
                self.update_books()
                self.save_books()
            elif choice == 4:
                self.delete_books()
                self.save_books()
            elif choice == 5:
                self.show_all_books()
            elif choice == 0:
                print("程序退出")
                break
            else:
                print("输入序号有误，请重新输入！")


if __name__ == '__main__':
    # 创建系统对象，启动程序
    system = BookSystem()
    system.run()
