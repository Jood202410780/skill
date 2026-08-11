from datetime import datetime

from sqlalchemy import (

    Column,

    Integer,

    String,

    Text,

    DateTime,

    ForeignKey,

    Boolean

)

from sqlalchemy.orm import relationship

from db import Base


# ==========================================

# USER

# ==========================================

class User(Base):

    __tablename__ = "users"

    id = Column(

        Integer,

        primary_key=True

    )

    username = Column(

        String(100),

        unique=True,

        nullable=False

    )

    email = Column(

        String(150),

        unique=True,

        nullable=False

    )

    password = Column(

        String(255),

        nullable=False

    )

    phone = Column(

        String(30)

    )

    age = Column(

        Integer

    )

    major = Column(

        String(100)

    )

    # Soft Delete

    is_deleted = Column(

        Boolean,

        default=False,

        nullable=False

    )

    deleted_at = Column(

        DateTime,

        nullable=True

    )

    created_at = Column(

        DateTime,

        default=datetime.utcnow,

        nullable=False

    )

    updated_at = Column(

        DateTime,

        default=datetime.utcnow,

        onupdate=datetime.utcnow,

        nullable=False

    )

    skills = relationship(

        "UserSkill",

        back_populates="user",

        cascade="all, delete-orphan"

    )


# ==========================================

# SKILL

# ==========================================

class Skill(Base):

    __tablename__ = "skills"

    id = Column(

        Integer,

        primary_key=True

    )

    name = Column(

        String(100),

        unique=True,

        nullable=False

    )

    description = Column(

        Text

    )

    # Soft Delete

    is_deleted = Column(

        Boolean,

        default=False,

        nullable=False

    )

    deleted_at = Column(

        DateTime,

        nullable=True

    )

    created_at = Column(

        DateTime,

        default=datetime.utcnow,

        nullable=False

    )

    updated_at = Column(

        DateTime,

        default=datetime.utcnow,

        onupdate=datetime.utcnow,

        nullable=False

    )

    users = relationship(

        "UserSkill",

        back_populates="skill",

        cascade="all, delete-orphan"

    )


# ==========================================

# USER SKILL

# ==========================================

class UserSkill(Base):

    __tablename__ = "user_skills"

    id = Column(

        Integer,

        primary_key=True

    )

    user_id = Column(

        Integer,

        ForeignKey("users.id"),

        nullable=False

    )

    skill_id = Column(

        Integer,

        ForeignKey("skills.id"),

        nullable=False

    )

    proficiency_level = Column(

        String(30),

        nullable=False

    )

    created_at = Column(

        DateTime,

        default=datetime.utcnow,

        nullable=False

    )

    updated_at = Column(

        DateTime,

        default=datetime.utcnow,

        onupdate=datetime.utcnow,

        nullable=False

    )

    user = relationship(

        "User",

        back_populates="skills"

    )

    skill = relationship(

        "Skill",

        back_populates="users"

    )


# ==========================================

# COURSE

# ==========================================

class Course(Base):

    __tablename__ = "courses"

    id = Column(

        Integer,

        primary_key=True

    )

    title = Column(

        String(200),

        nullable=False

    )

    description = Column(

        Text

    )

    instructor = Column(

        String(150)

    )

    skill_requirements = Column(

        Text

    )

    # Soft Delete

    is_deleted = Column(

        Boolean,

        default=False,

        nullable=False

    )

    deleted_at = Column(

        DateTime,

        nullable=True

    )

    created_at = Column(

        DateTime,

        default=datetime.utcnow,

        nullable=False

    )

    updated_at = Column(

        DateTime,

        default=datetime.utcnow,

        onupdate=datetime.utcnow,

        nullable=False

    )

    vector = relationship(

        "CourseVector",

        back_populates="course",

        uselist=False,

        cascade="all, delete-orphan"

    )


# ==========================================

# COURSE VECTOR

# ==========================================

class CourseVector(Base):

    __tablename__ = "course_vectors"

    id = Column(

        Integer,

        primary_key=True

    )

    course_id = Column(

        Integer,

        ForeignKey("courses.id"),

        nullable=False,

        unique=True

    )

    embedding_vector = Column(

        Text

    )

    created_at = Column(

        DateTime,

        default=datetime.utcnow,

        nullable=False

    )

    updated_at = Column(

        DateTime,

        default=datetime.utcnow,

        onupdate=datetime.utcnow,

        nullable=False

    )

    course = relationship(

        "Course",

        back_populates="vector"

    )


# ==========================================

# ALEMBIC METADATA

# ==========================================

metadata = Base.metadata
 