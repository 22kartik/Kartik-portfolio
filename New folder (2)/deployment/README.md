# Kartik's Portfolio Website

A modern, responsive portfolio website built with Flask, HTML, CSS, and JavaScript. This website showcases Kartik's skills, projects, and professional information in an elegant and interactive design.

## 🚀 Features

- **Responsive Design**: Works perfectly on desktop, tablet, and mobile devices
- **Modern UI/UX**: Clean, professional design with smooth animations
- **Interactive Elements**: Hover effects, scroll animations, and dynamic content
- **Contact Form**: Functional contact form with email integration
- **Project Showcase**: Detailed project cards with images and descriptions
- **Skills Display**: Visual representation of technical and soft skills
- **Resume Download**: PDF resume download functionality
- **SEO Optimized**: Proper meta tags and semantic HTML structure

## 📋 Pages

1. **Home**: Hero section with introduction and quick overview
2. **About**: Detailed personal information, education timeline, and achievements
3. **Skills**: Technical skills, programming languages, and competencies
4. **Projects**: Portfolio of projects with detailed descriptions
5. **Contact**: Contact form and multiple contact options

## 🛠️ Technologies Used

### Backend
- **Python 3.8+**
- **Flask**: Web framework
- **Flask-Mail**: Email functionality

### Frontend
- **HTML5**: Semantic markup
- **CSS3**: Modern styling with animations
- **JavaScript**: Interactive features and animations
- **Bootstrap 5**: Responsive framework
- **Font Awesome**: Icons

### Design Features
- **Responsive Grid System**
- **CSS Animations**
- **Hover Effects**
- **Scroll Animations**
- **Modern Color Scheme**

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd portfolio-website
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   
   **On Windows:**
   ```bash
   venv\Scripts\activate
   ```
   
   **On macOS/Linux:**
   ```bash
   source venv/bin/activate
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Configure email settings** (optional)
   
   Edit `app.py` and update the email configuration:
   ```python
   app.config['MAIL_USERNAME'] = 'your-email@gmail.com'
   app.config['MAIL_PASSWORD'] = 'your-app-password'
   ```

6. **Add your resume PDF**
   
   Place your resume PDF file in the `static` folder and name it `resume.pdf`

7. **Add profile and project images**
   
   Add your images to the `static/images` folder:
   - `profile.jpg` - Your profile picture
   - `wallpaper-app.jpg` - Wallpaper app project image
   - `facebook-clone.jpg` - Facebook clone project image
   - `photography-web.jpg` - Photography website project image

8. **Run the application**
   ```bash
   python app.py
   ```

9. **Open your browser**
   
   Navigate to `http://localhost:5000`

## 📁 Project Structure

```
portfolio-website/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── templates/            # HTML templates
│   ├── base.html         # Base template
│   ├── home.html         # Home page
│   ├── about.html        # About page
│   ├── skills.html       # Skills page
│   ├── projects.html     # Projects page
│   └── contact.html      # Contact page
├── static/               # Static files
│   ├── css/
│   │   └── style.css     # Custom styles
│   ├── js/
│   │   └── script.js     # JavaScript functionality
│   ├── images/           # Image assets
│   │   ├── profile.jpg
│   │   ├── wallpaper-app.jpg
│   │   ├── facebook-clone.jpg
│   │   └── photography-web.jpg
│   └── resume.pdf        # Resume file
└── venv/                 # Virtual environment (created during setup)
```

## ⚙️ Configuration

### Email Configuration
To enable email functionality, update the following in `app.py`:

```python
app.config['MAIL_USERNAME'] = 'your-email@gmail.com'
app.config['MAIL_PASSWORD'] = 'your-app-password'
```

**Note**: For Gmail, you'll need to use an App Password instead of your regular password.

### Customization
- **Personal Information**: Update personal details in `app.py`
- **Projects**: Modify the `projects` list in `app.py`
- **Skills**: Update the `skills` dictionary in `app.py`
- **Styling**: Customize colors and styles in `static/css/style.css`

## 🎨 Customization Guide

### Changing Colors
The main color scheme is defined in `static/css/style.css`:
```css
:root {
    --primary-color: #007bff;
    --secondary-color: #6610f2;
    --success-color: #28a745;
    --info-color: #17a2b8;
    --warning-color: #ffc107;
    --danger-color: #dc3545;
}
```

### Adding New Projects
Add new projects to the `projects` list in `app.py`:
```python
projects = [
    {
        'id': 4,
        'title': 'New Project',
        'description': 'Project description',
        'technologies': ['Python', 'Flask'],
        'duration': '30 Days',
        'team_size': 1,
        'environment': 'Windows, VS Code',
        'image': 'new-project.jpg'
    }
]
```

### Modifying Skills
Update the skills dictionary in `app.py`:
```python
skills = {
    'programming_languages': ['Python', 'JavaScript', 'HTML', 'CSS'],
    'databases': ['MySQL', 'PostgreSQL'],
    'operating_systems': ['Windows', 'Linux'],
    'interests': ['Web Development', 'AI/ML'],
    'interpersonal_skills': ['Leadership', 'Communication'],
    'languages': ['English', 'Hindi']
}
```

## 🚀 Deployment

### Local Development
```bash
python app.py
```

### Production Deployment
For production deployment, consider using:
- **Heroku**: Easy deployment with Git integration
- **PythonAnywhere**: Python-specific hosting
- **AWS**: Scalable cloud hosting
- **DigitalOcean**: VPS hosting

### Environment Variables
For production, set environment variables:
```bash
export FLASK_ENV=production
export SECRET_KEY=your-secret-key
export MAIL_USERNAME=your-email@gmail.com
export MAIL_PASSWORD=your-app-password
```

## 📱 Responsive Design

The website is fully responsive and optimized for:
- **Desktop**: 1200px and above
- **Tablet**: 768px - 1199px
- **Mobile**: Below 768px

## 🔧 Troubleshooting

### Common Issues

1. **Email not working**
   - Check email credentials in `app.py`
   - Ensure you're using an App Password for Gmail
   - Verify SMTP settings

2. **Images not loading**
   - Ensure images are in the `static/images` folder
   - Check file names match those in the templates
   - Verify file permissions

3. **Flask not running**
   - Check if virtual environment is activated
   - Verify all dependencies are installed
   - Check for port conflicts

### Error Messages
- **ModuleNotFoundError**: Run `pip install -r requirements.txt`
- **Port already in use**: Change port in `app.py` or kill existing process
- **Template not found**: Check file structure and template names

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📞 Support

For support or questions, please contact:
- **Email**: Kartikrajput2208@gmail.com
- **LinkedIn**: [Kartik Kumar](https://www.linkedin.com/in/kartik-kumar-7677aa243/)

## 🔄 Updates

### Version 1.0.0
- Initial release
- Complete portfolio website
- Responsive design
- Contact form functionality
- Project showcase
- Skills display

---

**Built with ❤️ by Kartik** 