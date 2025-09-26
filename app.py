from flask import Flask, render_template, request, redirect, url_for
import os

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads'

# In-memory database
posts = []

@app.route('/')
def home():
    return render_template('index.html', posts=posts)

@app.route('/upload', methods=['POST'])
def upload():
    file = request.files['image']
    caption = request.form['caption']

    if file:
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(filepath)

        posts.append({"image": file.filename, "caption": caption, "likes": 0, "comments": []})

    return redirect(url_for('home'))

@app.route('/like/<int:post_id>', methods=['POST'])
def like(post_id):
    posts[post_id]["likes"] += 1
    return redirect(url_for('home'))

@app.route('/comment/<int:post_id>', methods=['POST'])
def comment(post_id):
    new_comment = request.form['comment']
    posts[post_id]["comments"].append(new_comment)
    return redirect(url_for('home'))

if __name__ == '__main__':
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    app.run(debug=True)
