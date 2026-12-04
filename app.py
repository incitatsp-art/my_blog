# Импортируем инструменты Flask для работы сайта, шаблонов, форм и ошибок,
# а также наш класс BlogManager для управления постами
from flask import Flask, render_template, request, redirect, url_for, abort
from models import BlogManager

# Создаем экземпляр веб-приложения Flask и объект менеджера блога
app = Flask(__name__)
blog = BlogManager()


# Главная страница: загружает список всех постов и передает их в шаблон index.html
@app.route('/')
def home():
    posts = blog.get_all_posts()
    return render_template("index.html", posts=posts)


# Страница «О блоге»: просто отображает статичный HTML-шаблон about.html
@app.route('/about')
def about():
    return render_template("about.html")


# Страница создания поста:
# - при GET-запросе просто показывает пустую форму (create.html)
# - при POST-запросе забирает данные из формы, сохраняет пост и перекидывает на главную
@app.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        title = request.form['title']
        content = request.form['content']
        blog.add_post(title, content)
        return redirect(url_for('home'))
    return render_template("create.html")


# Страница отдельного поста: принимает его ID, ищет пост в базе
# Если пост не найден — прерывает работу ошибкой 404, иначе открывает post.html
@app.route('/post/<int:post_id>')
def post(post_id):
    found_post = blog.get_post_by_id(post_id)
    if found_post is None:
        abort(404)
    return render_template("post.html", post=found_post)


# Перехватчик ошибки 404: срабатывает при вызове abort(404) или неверном адресе
# и показывает красивую страницу 404.html со статусом 404
@app.errorhandler(404)
def not_found(error):
    return render_template("404.html"), 404


# Точка входа: запускает локальный сервер разработки в режиме отладки (debug=True)
if __name__ == '__main__':
    app.run(debug=True)