from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/courses')
def courses():
    return render_template('courses.html')

@app.route('/teachers')
def teachers():
    faculty = [
        {"name": "S.K. Mishra", "subject": "Physics Expert", "qual": "M.Sc. Physics, 12 Years Experience", "bio": "Specializes in Mechanics and Electrodynamics. Known for simplifying complex concepts using real-life examples. Has mentored over 500+ successful JEE aspirants."},
        {"name": "R.K. Singh", "subject": "Mathematics Expert", "qual": "M.Sc. Maths, 10 Years Experience", "bio": "Expert in Calculus and Algebra. His problem-solving techniques are legendary among students. Focuses on speed and accuracy for competitive exams."},
        {"name": "Anjali Verma", "subject": "Biology Faculty", "qual": "B.Sc. Botany, 8 Years Experience", "bio": "Passionate about Botany and Zoology. Her diagrams and mnemonic techniques help students memorize vast syllabi effortlessly."},
        {"name": "Vikram Jha", "subject": "Chemistry Expert", "qual": "M.Sc. Chemistry, 15 Years Experience", "bio": "Master of Organic and Inorganic Chemistry. He makes chemical reactions easy to understand and remember. Former faculty at Kota."},
        {"name": "P.K. Sharma", "subject": "English Faculty", "qual": "M.A. English, 7 Years Experience", "bio": "Focuses on grammar and communication skills. Helps students improve their writing for Board exams and competitive entrance tests."},
        {"name": "Amit Kumar", "subject": "Physics Faculty", "qual": "B.Tech, 5 Years Experience", "bio": "An IIT alumnus who brings a practical approach to Physics. Great at visualizing problems and teaching numerical solving strategies."},
        {"name": "Suman Gupta", "subject": "Chemistry Faculty", "qual": "M.Sc. Chemistry, 6 Years Experience", "bio": "Specializes in Physical Chemistry. Her methodical approach helps students grasp thermodynamics and equilibrium concepts thoroughly."},
        {"name": "Rahul Roy", "subject": "Maths Faculty", "qual": "M.Sc. Mathematics, 9 Years Experience", "bio": "Dedicated to building a strong foundation in Mathematics for junior students. patiently clears doubts and strengthens basics."},
        {"name": "Neha Sinha", "subject": "Biology Faculty", "qual": "M.Sc. Zoology, 5 Years Experience", "bio": "Focuses on Human Physiology and Genetics. Her interactive classes make biology interesting and easy to retain."},
        {"name": "Vikas Pandey", "subject": "Commerce Expert", "qual": "M.Com, CA Inter, 8 Years Experience", "bio": "Expert in Accountancy and Business Studies. Guides students towards CA/CS foundations with practical industry insights."},
        {"name": "Riya Das", "subject": "Economics Faculty", "qual": "M.A. Economics, 6 Years Experience", "bio": "Simplifies micro and macroeconomics. Helps students understand market dynamics and score well in board exams."},
        {"name": "Manoj Tiwari", "subject": "Hindi Faculty", "qual": "M.A. Hindi, 15 Years Experience", "bio": "A veteran teacher who instills a love for the language. His guidance ensures high scores in potential scoring subjects like Hindi."},
        {"name": "Sanjay Yadav", "subject": "Social Science", "qual": "M.A. History, 10 Years Experience", "bio": "Makes History and Civics come alive with storytelling. Helps students connect past events to present contexts."},
        {"name": "Deepak Verma", "subject": "Reasoning & Aptitude", "qual": "MBA, 6 Years Experience", "bio": "Prepares students for competitive exams requiring mental ability strings. Sharpens logical thinking and problem-solving speed."},
        {"name": "Arun Singh", "subject": "Computer Science", "qual": "MCA, 8 Years Experience", "bio": "Teaches programming and computer basics. Ensures students stay updated with the latest in technology and coding."}
    ]
    return render_template('teachers.html', teachers=faculty)

@app.route('/results')
def results():
    return render_template('results.html')

@app.route('/facilities')
def facilities():
    return render_template('facilities.html')

@app.route('/gallery')
def gallery():
    return render_template('gallery.html')

@app.route('/faq')
def faq():
    return render_template('faq.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

if __name__ == '__main__':
    app.run(debug=True)
