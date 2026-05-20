from flask import Flask, render_template, request, redirect, url_for
from models import db, Workout
from sqlalchemy import func

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///workouts.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()

# --- RUTAS ---

@app.route('/')
def index():
    workouts = Workout.query.order_by(Workout.date.desc()).all()
    return render_template('index.html', workouts=workouts)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        workout = Workout(
            exercise=request.form['exercise'],
            sets=int(request.form['sets']),
            reps=int(request.form['reps']),
            weight_kg=float(request.form['weight_kg']) if request.form['weight_kg'] else None,
            duration_min=int(request.form['duration_min']) if request.form['duration_min'] else None,
            notes=request.form['notes']
        )
        db.session.add(workout)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('add.html')

@app.route('/delete/<int:id>')
def delete(id):
    workout = Workout.query.get_or_404(id)
    db.session.delete(workout)
    db.session.commit()
    return redirect(url_for('index'))

@app.route('/stats')
def stats():
    total = Workout.query.count()
    most_common = db.session.query(
        Workout.exercise, func.count(Workout.exercise).label('count')
    ).group_by(Workout.exercise).order_by(func.count(Workout.exercise).desc()).first()

    return render_template('stats.html', total=total, most_common=most_common)

if __name__ == '__main__':
    app.run(debug=True)