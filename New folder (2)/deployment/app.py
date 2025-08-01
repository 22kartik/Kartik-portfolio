from flask import Flask, render_template, request, redirect, url_for, flash, send_file
from flask_mail import Mail, Message
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'

# Email configuration
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'your-email@gmail.com'  # Replace with your email
app.config['MAIL_PASSWORD'] = 'your-app-password'     # Replace with your app password

mail = Mail(app)

# Project data based on your resume
projects = [
    {
        'id': 1,
        'title': 'Wallpaper App',
        'description': 'A Flutter application that provides users with different wallpapers. Users can search for wallpapers according to their interests.',
        'technologies': ['Flutter', 'Dart'],
        'duration': '45 Days',
        'team_size': 3,
        'environment': 'Windows',
        'image': 'wallpaper-app.jpg'
    },
    {
        'id': 2,
        'title': 'Facebook UI Clone',
        'description': 'A User Interface clone of Facebook created using different APIs of Flutter and Dart.',
        'technologies': ['Flutter', 'Dart'],
        'duration': '45 Days',
        'team_size': 1,
        'environment': 'Windows, VS Code',
        'image': 'facebook-clone.jpg'
    },
    {
        'id': 3,
        'title': 'Photography Web Page',
        'description': 'A web page where people can upload their photos for free.',
        'technologies': ['HTML', 'CSS'],
        'duration': '2 Days',
        'team_size': 1,
        'environment': 'Windows, VS Code',
        'image': 'photography-web.jpg'
    }
]

# Skills data based on your resume
skills = {
    'programming_languages': ['C', 'C++', 'Core Java', 'Flutter', 'HTML', 'CSS'],
    'databases': ['MySQL'],
    'operating_systems': ['Windows'],
    'interests': ['Software Engineering', 'Artificial Intelligence', 'Data Science'],
    'interpersonal_skills': ['Team Leadership', 'Management & Coordination', 'Decision Making & Analytical Skills', 'Speaking and Writing Skills', 'Team Work'],
    'languages': ['English', 'Hindi', 'Punjabi']
}

@app.route('/')
def home():
    return render_template('home.html', projects=projects)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/skills')
def skills_page():
    return render_template('skills.html', skills=skills)

@app.route('/projects')
def projects_page():
    return render_template('projects.html', projects=projects)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        subject = request.form['subject']
        message = request.form['message']
        
        try:
            msg = Message(
                subject=f'Portfolio Contact: {subject}',
                sender=email,
                recipients=[app.config['MAIL_USERNAME']],
                body=f"""
                Name: {name}
                Email: {email}
                Subject: {subject}
                
                Message:
                {message}
                """
            )
            mail.send(msg)
            flash('Thank you for your message! I will get back to you soon.', 'success')
        except Exception as e:
            flash('Sorry, there was an error sending your message. Please try again later.', 'error')
        
        return redirect(url_for('contact'))
    
    return render_template('contact.html')

@app.route('/download-resume')
def download_resume():
    # You'll need to add your actual resume PDF to the static folder
    resume_path = os.path.join(app.static_folder, 'resume.pdf')
    if os.path.exists(resume_path):
        return send_file(resume_path, as_attachment=True)
    else:
        flash('Resume file not found.', 'error')
        return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=int(os.environ.get('PORT', 5000))) 