from flask import Flask, request, jsonify, render_template

from flask_jwt_extended import (

    JWTManager,

    create_access_token,

    jwt_required,

    get_jwt_identity

)

from sqlalchemy.exc import IntegrityError

from datetime import datetime

import bcrypt

from config import JWT_SECRET_KEY

from db import SessionLocal

from models import User, Skill, UserSkill, Course

app = Flask(__name__)

app.config["JWT_SECRET_KEY"] = JWT_SECRET_KEY

jwt = JWTManager(app)

def get_db():

    return SessionLocal()

def get_current_user(db):

    user_id = get_jwt_identity()

    try:

        user_id = int(user_id)

    except (ValueError, TypeError):

        return None

    return db.query(User).filter(
User.id == user_id,

        User.is_deleted == False

    ).first()

def hash_password(password):

    return bcrypt.hashpw(

        password.encode("utf-8"),

        bcrypt.gensalt()

    ).decode("utf-8")

def check_password(password, hashed_password):

    try:

        return bcrypt.checkpw(

            password.encode("utf-8"),

            hashed_password.encode("utf-8")

        )

    except Exception:

        return False

def user_to_dict(user):

    return {

        "id": user.id,

        "username": user.username,

        "email": user.email,

        "phone": user.phone,

        "age": user.age,

        "major": user.major,

        "is_deleted": user.is_deleted,

        "deleted_at": user.deleted_at.isoformat()

        if user.deleted_at else None

    }

def skill_to_dict(skill):

    return {

        "id": skill.id,

        "name": skill.name,

        "description": skill.description,

        "is_deleted": skill.is_deleted,

        "deleted_at": skill.deleted_at.isoformat()

        if skill.deleted_at else None

    }

def course_to_dict(course):

    return {

        "id": course.id,

        "title": course.title,

        "description": course.description,

        "instructor": course.instructor,

        "skill_requirements": course.skill_requirements,

        "is_deleted": course.is_deleted,

        "deleted_at": course.deleted_at.isoformat()

        if course.deleted_at else None

    }

@app.route("/")

def home():

    return render_template("login.html")


@app.route("/login_page")

def login_page():

    return render_template("login.html")


@app.route("/register_page")

def register_page():

    return render_template("register.html")


@app.route("/profile_page")

def profile_page():

    return render_template("profile.html")


@app.route("/skills_page")

def skills_page():

    return render_template("skills.html")


@app.route("/courses_page")

def courses_page():

    return render_template("courses.html")

@app.route("/course_details_page")

def course_details_page():

   return render_template("course_details.html")

@app.route("/api/health", methods=["GET"])

def health_check():

    return jsonify({

        "message": "Skills Utilization Platform API is running"

    }), 200

@app.route("/api/register", methods=["POST"])

def register():

    print("========== REGISTER REQUEST ==========")

    data = request.get_json(silent=True)

    if data is None:

        data = request.form.to_dict()

    print("REGISTER DATA:", data)

    if not data:

        return jsonify({

            "message": "No registration data received"

        }), 400

    username = data.get("username", "").strip()

    email = data.get("email", "").strip()

    password = data.get("password", "")

    phone = data.get("phone", "").strip()

    age = data.get("age")

    major = data.get("major", "").strip()

    if not username:

        return jsonify({

            "message": "Username is required"

        }), 400

    if not email:

        return jsonify({

            "message": "Email is required"

        }), 400

    if not password:

        return jsonify({

            "message": "Password is required"

        }), 400

    if age == "":

        age = None

    if age is not None:

        try:

            age = int(age)

        except (ValueError, TypeError):

            return jsonify({

                "message": "Age must be a number"

            }), 400

    db = get_db()

    try:

        existing_username = db.query(User).filter(

            User.username == username

        ).first()

        if existing_username:

            return jsonify({

                "message": "Username already exists"

            }), 409

        existing_email = db.query(User).filter(

            User.email == email

        ).first()

        if existing_email:

            return jsonify({

                "message": "Email already exists"

            }), 409

        new_user = User(

            username=username,

            email=email,

            password=hash_password(password),

            phone=phone or None,

            age=age,

            major=major or None,

            is_deleted=False,

            deleted_at=None

        )

        db.add(new_user)

        db.commit()

        db.refresh(new_user)

        access_token = create_access_token(

            identity=str(new_user.id)

        )

        print("REGISTER SUCCESS:", new_user.email)

        return jsonify({

            "message": "Registration successful",

            "access_token": access_token,

            "user": user_to_dict(new_user)

        }), 201

    except IntegrityError as error:

        db.rollback()

        print("REGISTER INTEGRITY ERROR:", error)

        return jsonify({

            "message": "Username or email already exists"

        }), 409

    except Exception as error:

        db.rollback()

        print("REGISTER ERROR:", error)

        return jsonify({

            "message": "Registration failed",

            "error": str(error)

        }), 500

    finally:

        db.close()

@app.route("/api/login", methods=["POST"])

def login():

    db = get_db()

    try:

        data = request.get_json(silent=True) or {}

        email = data.get("email", "").strip()

        password = data.get("password", "")

        print("========== LOGIN REQUEST ==========")

        print("LOGIN EMAIL:", email)

        if not email or not password:

            return jsonify({

                "message": "Email and password are required"

            }), 400

        user = db.query(User).filter(

            User.email == email,

            User.is_deleted == False

        ).first()

        if not user:

            print("LOGIN FAILED: USER NOT FOUND")

            return jsonify({

                "message": "Invalid email or password"

            }), 401

        print("USER FOUND:", user.username)

        if not check_password(password, user.password):

            print("LOGIN FAILED: WRONG PASSWORD")

            return jsonify({

                "message": "Invalid email or password"

            }), 401

        access_token = create_access_token(

            identity=str(user.id)

        )

        print("LOGIN SUCCESS:", user.email)

        return jsonify({

            "message": "Login successful",

            "access_token": access_token,

            "user": user_to_dict(user)

        }), 200

    except Exception as error:

        print("LOGIN ERROR:", error)

        return jsonify({

            "message": "Login error",

            "error": str(error)

        }), 500

    finally:

        db.close()

@app.route("/api/profile", methods=["GET"])

@jwt_required()

def get_profile():

    db = get_db()

    try:

        user = get_current_user(db)

        if not user:

            return jsonify({

                "message": "User not found"

            }), 404

        return jsonify(

            user_to_dict(user)

        ), 200

    finally:

        db.close()

@app.route("/api/profile", methods=["PUT"])

@jwt_required()

def update_profile_put():

    db = get_db()

    try:

        user = get_current_user(db)

        if not user:

            return jsonify({

                "message": "User not found"

            }), 404

        data = request.get_json(silent=True) or {}

        username = data.get("username")

        email = data.get("email")

        phone = data.get("phone")

        age = data.get("age")

        major = data.get("major")

        if not username or not email:

            return jsonify({

                "message": "Username and email are required"

            }), 400

        if age not in (None, ""):

            try:

                age = int(age)

            except (ValueError, TypeError):

                return jsonify({

                    "message": "Age must be a number"

                }), 400

        else:

            age = None

        existing_username = db.query(User).filter(

            User.username == username,
User.id != user.id,

            User.is_deleted == False

        ).first()

        if existing_username:

            return jsonify({

                "message": "Username already exists"

            }), 409

        existing_email = db.query(User).filter(

            User.email == email,
User.id != user.id,

            User.is_deleted == False

        ).first()

        if existing_email:

            return jsonify({

                "message": "Email already exists"

            }), 409

        user.username = username.strip()

        user.email = email.strip()

        user.phone = phone.strip() if phone else None

        user.age = age

        user.major = major.strip() if major else None

        db.commit()

        db.refresh(user)

        return jsonify({

            "message": "Profile updated successfully",

            "user": user_to_dict(user)

        }), 200

    except IntegrityError:

        db.rollback()

        return jsonify({

            "message": "Username or email already exists"

        }), 409

    except Exception as error:

        db.rollback()

        return jsonify({

            "message": "Profile update failed",

            "error": str(error)

        }), 500

    finally:

        db.close()

@app.route("/api/profile", methods=["PATCH"])

@jwt_required()

def update_profile_patch():

    db = get_db()

    try:

        user = get_current_user(db)

        if not user:

            return jsonify({

                "message": "User not found"

            }), 404

        data = request.get_json(silent=True) or {}

        if "username" in data:

            username = data["username"].strip()

            if not username:

                return jsonify({

                    "message": "Username cannot be empty"

                }), 400

            existing_username = db.query(User).filter(

                User.username == username,
User.id != user.id,

                User.is_deleted == False

            ).first()

            if existing_username:

                return jsonify({

                    "message": "Username already exists"

                }), 409

            user.username = username

        if "email" in data:

            email = data["email"].strip()

            if not email:

                return jsonify({

                    "message": "Email cannot be empty"

                }), 400

            existing_email = db.query(User).filter(

                User.email == email,
User.id != user.id,

                User.is_deleted == False

            ).first()

            if existing_email:

                return jsonify({

                    "message": "Email already exists"

                }), 409

            user.email = email

        if "phone" in data:

            user.phone = data["phone"] or None

        if "age" in data:

            if data["age"] in ("", None):

                user.age = None

            else:

                try:

                    user.age = int(data["age"])

                except (ValueError, TypeError):

                    return jsonify({

                        "message": "Age must be a number"

                    }), 400

        if "major" in data:

            user.major = data["major"] or None

        db.commit()

        db.refresh(user)

        return jsonify({

            "message": "Profile partially updated successfully",

            "user": user_to_dict(user)

        }), 200

    except IntegrityError:

        db.rollback()

        return jsonify({

            "message": "Username or email already exists"

        }), 409

    except Exception as error:

        db.rollback()

        return jsonify({

            "message": "Profile update failed",

            "error": str(error)

        }), 500

    finally:

        db.close()

@app.route("/api/profile", methods=["DELETE"])

@jwt_required()

def delete_profile():

    db = get_db()

    try:

        user = get_current_user(db)

        if not user:

            return jsonify({

                "message": "User not found"

            }), 404

        user.is_deleted = True

        user.deleted_at = datetime.utcnow()

        db.commit()

        return jsonify({

            "message": "Profile deleted successfully"

        }), 200

    except Exception as error:

        db.rollback()

        return jsonify({

            "message": "Profile deletion failed",

            "error": str(error)

        }), 500

    finally:

        db.close()

@app.route("/api/profile/restore", methods=["POST"])

@jwt_required()

def restore_profile():

    db = get_db()

    try:

        user_id = get_jwt_identity()

        user = db.query(User).filter(
User.id == int(user_id)

        ).first()

        if not user:

            return jsonify({

                "message": "User not found"

            }), 404

        user.is_deleted = False

        user.deleted_at = None

        db.commit()

        db.refresh(user)

        return jsonify({

            "message": "Profile restored successfully",

            "user": user_to_dict(user)

        }), 200

    except Exception as error:

        db.rollback()

        return jsonify({

            "message": "Profile restore failed",

            "error": str(error)

        }), 500

    finally:

        db.close()

@app.route("/api/skills", methods=["GET"])

@jwt_required()

def get_skills():

    db = get_db()

    try:

        user = get_current_user(db)

        if not user:

            return jsonify({

                "message": "User not found"

            }), 404

        skills = db.query(Skill).filter(

            Skill.is_deleted == False

        ).all()

        return jsonify([

            skill_to_dict(skill)

            for skill in skills

        ]), 200

    finally:

        db.close()

@app.route("/api/skills", methods=["POST"])

@jwt_required()

def create_skill():

    db = get_db()

    try:

        data = request.get_json(silent=True) or {}

        name = data.get("name", "").strip()

        description = data.get("description")

        if not name:

            return jsonify({

                "message": "Skill name is required"

            }), 400

        existing = db.query(Skill).filter(

            Skill.name == name

        ).first()

        if existing:

            if existing.is_deleted:

                return jsonify({

                    "message": "Skill exists but is deleted. Restore it instead."

                }), 409

            return jsonify({

                "message": "Skill already exists"

            }), 409

        skill = Skill(

            name=name,

            description=description,

            is_deleted=False,

            deleted_at=None

        )

        db.add(skill)

        db.commit()

        db.refresh(skill)

        return jsonify({

            "message": "Skill created successfully",

            "skill": skill_to_dict(skill)

        }), 201

    except IntegrityError:

        db.rollback()

        return jsonify({

            "message": "Skill already exists"

        }), 409

    finally:

        db.close()

@app.route("/api/skills/<int:skill_id>", methods=["PUT"])

@jwt_required()

def update_skill_put(skill_id):

    db = get_db()

    try:

        skill = db.query(Skill).filter(
Skill.id == skill_id,

            Skill.is_deleted == False

        ).first()

        if not skill:

            return jsonify({

                "message": "Skill not found"

            }), 404

        data = request.get_json(silent=True) or {}

        name = data.get("name")

        description = data.get("description")

        if not name:

            return jsonify({

                "message": "Skill name is required"

            }), 400

        skill.name = name.strip()

        skill.description = description

        db.commit()

        db.refresh(skill)

        return jsonify({

            "message": "Skill updated successfully",

            "skill": skill_to_dict(skill)

        }), 200

    except IntegrityError:

        db.rollback()

        return jsonify({

            "message": "Skill name already exists"

        }), 409

    finally:

        db.close()

@app.route("/api/skills/<int:skill_id>", methods=["PATCH"])

@jwt_required()

def update_skill_patch(skill_id):

    db = get_db()

    try:

        skill = db.query(Skill).filter(
Skill.id == skill_id,

            Skill.is_deleted == False

        ).first()

        if not skill:

            return jsonify({

                "message": "Skill not found"

            }), 404

        data = request.get_json(silent=True) or {}

        if "name" in data:

            name = data["name"].strip()

            if not name:

                return jsonify({

                    "message": "Skill name cannot be empty"

                }), 400

            skill.name = name

        if "description" in data:

            skill.description = data["description"]

        db.commit()

        db.refresh(skill)

        return jsonify({

            "message": "Skill partially updated successfully",

            "skill": skill_to_dict(skill)

        }), 200

    except IntegrityError:

        db.rollback()

        return jsonify({

            "message": "Skill name already exists"

        }), 409

    finally:

        db.close()
@app.route("/api/skills/<int:skill_id>", methods=["DELETE"])

@jwt_required()

def delete_skill(skill_id):

    db = get_db()

    try:

        skill = db.query(Skill).filter(
Skill.id == skill_id,

            Skill.is_deleted == False

        ).first()

        if not skill:

            return jsonify({

                "message": "Skill not found"

            }), 404

        skill.is_deleted = True

        skill.deleted_at = datetime.utcnow()

        db.commit()

        return jsonify({

            "message": "Skill deleted successfully"

        }), 200

    except Exception as error:

        db.rollback()

        return jsonify({

            "message": "Skill deletion failed",

            "error": str(error)

        }), 500

    finally:

        db.close()

@app.route("/api/skills/<int:skill_id>/restore", methods=["POST"])

@jwt_required()

def restore_skill(skill_id):

    db = get_db()

    try:

        skill = db.query(Skill).filter(
Skill.id == skill_id

        ).first()

        if not skill:

            return jsonify({

                "message": "Skill not found"

            }), 404

        skill.is_deleted = False

        skill.deleted_at = None

        db.commit()

        db.refresh(skill)

        return jsonify({

            "message": "Skill restored successfully",

            "skill": skill_to_dict(skill)

        }), 200

    finally:

        db.close()

@app.route("/api/courses", methods=["GET"])
@jwt_required(optional=True)
def get_courses():
   db = get_db()
   try:
       q = request.args.get("q", "").strip()
       skill = request.args.get("skill", "").strip()
       instructor = request.args.get("instructor", "").strip()
       page = request.args.get("page", 1, type=int)
       limit = request.args.get("limit", 10, type=int)
       sort = request.args.get("sort", "title").strip().lower()
     
       if page < 1:
           page = 1
       if limit < 1:
           limit = 10
       if limit > 100:
           limit = 100
       query = db.query(Course).filter(
           Course.is_deleted == False
       )
    
       if q:
           search = f"%{q}%"
           query = query.filter(
               (Course.title.ilike(search)) |
               (Course.description.ilike(search)) |
               (Course.instructor.ilike(search)) |
               (Course.skill_requirements.ilike(search))
           )
      
       if skill:
           skill_search = f"%{skill}%"
           query = query.filter(
               Course.skill_requirements.ilike(skill_search)
           )
       
       if instructor:
           instructor_search = f"%{instructor}%"
           query = query.filter(
               Course.instructor.ilike(instructor_search)
           )
      
       if sort == "title":
           query = query.order_by(
               Course.title.asc()
           )
       elif sort == "title_desc":
           query = query.order_by(
               Course.title.desc()
           )
       elif sort == "instructor":
           query = query.order_by(
               Course.instructor.asc()
           )
       elif sort == "newest":
           query = query.order_by(
               Course.created_at.desc()
           )
       elif sort == "oldest":
           query = query.order_by(
               Course.created_at.asc()
           )
       else:
           # Default sorting
           query = query.order_by(
               Course.title.asc()
           )
      
       total = query.count()
      
       offset = (page - 1) * limit
       courses = query.offset(offset).limit(limit).all()
      
       return jsonify({
           "courses": [
               course_to_dict(course)
               for course in courses
           ],
           "pagination": {
               "page": page,
               "limit": limit,
               "total": total,
               "pages": (
                   (total + limit - 1) // limit
                   if total > 0
                   else 0
               )
           },
           "filters": {
               "q": q,
               "skill": skill,
               "instructor": instructor,
               "sort": sort
           }
       }), 200
   except Exception as error:
       print("COURSES ERROR:", error)
       return jsonify({
           "message": "Failed to load courses",
           "error": str(error)
       }), 500
   finally:
       db.close()

@app.route("/api/courses/<int:course_id>", methods=["GET"])

@jwt_required()

def get_course(course_id):

    db = SessionLocal()

    try:

        course = db.query(Course).filter(
Course.id == course_id,

            Course.is_deleted == False

        ).first()

        if not course:

            return jsonify({

                "message": "Course not found"

            }), 404

        return jsonify({

            "id": course.id,

            "title": course.title,

            "description": course.description,

            "instructor": course.instructor,

            "skill_requirements": course.skill_requirements

        }), 200

    except Exception as error:

        print("COURSE DETAILS ERROR:", error)

        return jsonify({

            "message": "Failed to load course",

            "error": str(error)

        }), 500

    finally:

        db.close()
 
@app.route("/api/courses", methods=["POST"])

@jwt_required()

def create_course():

    db = get_db()

    try:

        data = request.get_json(silent=True) or {}

        title = data.get("title", "").strip()

        description = data.get("description")

        instructor = data.get("instructor")

        skill_requirements = data.get("skill_requirements")

        if not title:

            return jsonify({

                "message": "Course title is required"

            }), 400

        course = Course(

            title=title,

            description=description,

            instructor=instructor,

            skill_requirements=skill_requirements,

            is_deleted=False,

            deleted_at=None

        )

        db.add(course)

        db.commit()

        db.refresh(course)

        return jsonify({

            "message": "Course created successfully",

            "course": course_to_dict(course)

        }), 201

    except Exception as error:

        db.rollback()

        return jsonify({

            "message": "Course creation failed",

            "error": str(error)

        }), 500

    finally:

        db.close()

@app.route("/api/courses/<int:course_id>", methods=["PUT"])

@jwt_required()

def update_course_put(course_id):

    db = get_db()

    try:

        course = db.query(Course).filter(
Course.id == course_id,

            Course.is_deleted == False

        ).first()

        if not course:

            return jsonify({

                "message": "Course not found"

            }), 404

        data = request.get_json(silent=True) or {}

        title = data.get("title")

        description = data.get("description")

        instructor = data.get("instructor")

        skill_requirements = data.get("skill_requirements")

        if not title:

            return jsonify({

                "message": "Course title is required"

            }), 400

        course.title = title.strip()

        course.description = description

        course.instructor = instructor

        course.skill_requirements = skill_requirements

        db.commit()

        db.refresh(course)

        return jsonify({

            "message": "Course updated successfully",

            "course": course_to_dict(course)

        }), 200

    finally:

        db.close()

@app.route("/api/courses/<int:course_id>", methods=["PATCH"])

@jwt_required()

def update_course_patch(course_id):

    db = get_db()

    try:

        course = db.query(Course).filter(
Course.id == course_id,

            Course.is_deleted == False

        ).first()

        if not course:

            return jsonify({

                "message": "Course not found"

            }), 404

        data = request.get_json(silent=True) or {}

        if "title" in data:

            title = data["title"].strip()

            if not title:

                return jsonify({

                    "message": "Course title cannot be empty"

                }), 400

            course.title = title

        if "description" in data:

            course.description = data["description"]

        if "instructor" in data:

            course.instructor = data["instructor"]

        if "skill_requirements" in data:

            course.skill_requirements = data["skill_requirements"]

        db.commit()

        db.refresh(course)

        return jsonify({

            "message": "Course partially updated successfully",

            "course": course_to_dict(course)

        }), 200

    finally:

        db.close()

@app.route("/api/courses/<int:course_id>", methods=["DELETE"])

@jwt_required()

def delete_course(course_id):

    db = get_db()

    try:

        course = db.query(Course).filter(
Course.id == course_id,

            Course.is_deleted == False

        ).first()

        if not course:

            return jsonify({

                "message": "Course not found"

            }), 404

        course.is_deleted = True

        course.deleted_at = datetime.utcnow()

        db.commit()

        return jsonify({

            "message": "Course deleted successfully"

        }), 200

    finally:

        db.close()

@app.route("/api/courses/<int:course_id>/restore", methods=["POST"])

@jwt_required()

def restore_course(course_id):

    db = get_db()

    try:

        course = db.query(Course).filter(
Course.id == course_id

        ).first()

        if not course:

            return jsonify({

                "message": "Course not found"

            }), 404

        course.is_deleted = False

        course.deleted_at = None

        db.commit()

        db.refresh(course)

        return jsonify({

            "message": "Course restored successfully",

            "course": course_to_dict(course)

        }), 200

    finally:

        db.close()

@app.route("/api/logout", methods=["POST"])

@jwt_required()

def logout():

    return jsonify({

        "message": "Logout successful"

    }), 200
@app.route("/api/recommend", methods=["POST"])

@jwt_required()

def recommend_courses():

    db = SessionLocal()

    try:

        user_id = int(get_jwt_identity())

        user_skills = db.query(UserSkill).join(Skill).filter(

            UserSkill.user_id == user_id

        ).all()

        user_skill_names = [

            item.skill.name.lower()

            for item in user_skills

            if item.skill and item.skill.name

        ]

        courses = db.query(Course).filter(

            Course.is_deleted == False

        ).all()

        recommendations = []

        for course in courses:

            requirements = (

                course.skill_requirements or ""

            ).lower()

            matched_skills = []

            for skill_name in user_skill_names:

                if skill_name in requirements:

                    matched_skills.append(skill_name)

            if matched_skills:

                score = round(

                    (len(matched_skills) / len(user_skill_names)) * 100,

                    2

                )

                recommendations.append({

                    "course": {

                        "id": course.id,

                        "title": course.title,

                        "description": course.description,

                        "instructor": course.instructor,

                        "skill_requirements": course.skill_requirements

                    },

                    "score": score,

                    "matched_skills": matched_skills,

                    "reason": (

                        "This course matches your skills: "

                        + ", ".join(matched_skills)

                    )

                })

        recommendations.sort(

            key=lambda item: item["score"],

            reverse=True

        )

        return jsonify({

            "recommendations": recommendations[:5]

        }), 200

    except Exception as error:

        print("RECOMMENDATION ERROR:", error)

        return jsonify({

            "message": "Failed to generate recommendations",

            "error": str(error)

        }), 500

    finally:

        db.close()
 

if __name__ == "__main__":

    app.run(

        host="127.0.0.1",

        port=5000,

        debug=True

    )
 