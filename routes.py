from datetime import date, timedelta
from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from models import db, Habit, HabitLog
from forms import HabitForm

main_bp = Blueprint("main", __name__)

@main_bp.route("/")
def index():
    return render_template("index.html")

@main_bp.route("/dashboard")
@login_required
def dashboard():
    habits = Habit.query.filter_by(user_id=current_user.id).all()
    days = [date.today() - timedelta(days=i) for i in range(6, -1, -1)]
    logs_map = {(l.habit_id, l.date): l for h in habits for l in h.logs}
    return render_template("dashboard.html", habits=habits, days=days, logs_map=logs_map)

@main_bp.route("/habit/new", methods=["GET", "POST"])
@login_required
def new_habit():
    form = HabitForm()
    if form.validate_on_submit():
        h = Habit(user_id=current_user.id, name=form.name.data, description=form.description.data, frequency=form.frequency.data)
        db.session.add(h)
        db.session.commit()
        flash("New Habit Created")
        return redirect(url_for("main.dashboard"))
    render_template('habit_form.html', form=form)

@main_bp.route("/habit/<int:habit_id>/delete", methods=["POST"])
@login_required
def delete_habit(habit_id):
    h = Habit.query.filter_by(id=habit_id, user_id = current_user.id).first_or_404()
    db.session.delete(h)
    db.session.commit()
    flash("Habit Deleted", 'info')
    return redirect(url_for("main.dashboard"))

@main_bp.route("/habit/toggle", methods=["POST"])
@login_required
def toggle_habit():
    habit_id = int(request.form["habit_id"])
    day_str = request.form["date"]  # "YYYY-MM-DD"
    d = date.fromisoformat(day_str)
    habit = Habit.query.filter_by(id=habit_id, user_id=current_user.id).first_or_404()
    log = HabitLog.query.filter_by(habit_id=habit.id, date=d).first()
    if log:
        log.completed = not log.completed
    else:
        log = HabitLog(habit_id=habit.id, date=d, completed=True)
        db.session.add(log)
    db.session.commit()
    return jsonify({"ok": True, "completed": log.completed})