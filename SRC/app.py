from sqlalchemy import create_engine, Column, INTEGER, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker

#===========================================================
engine = create_engine("sqlite:///School.db", echo=False)
Base = declarative_base()
#===========================================================
class Student(Base):
    __tablename__ = "Student"
    
    id = Column(INTEGER, primary_key=True)
    name = Column(String, nullable=False)
    score = Column(Float)
    
#===========================================================
Base.metadata.create_all(engine)
#===========================================================
session = sessionmaker(bind=engine)
db = session()
#===========================================================

#create
# student_1 = Student(name="Sara", score=18)
# student_2 = Student(name="Reza", score=16.5)

# db.add_all([student_1, student_2])
# db.commit()

#===========================================================

#read
# student_list = db.query(Student).all()
# for item in student_list:
#     print(item.id)
#     print(item.name)
#     print(item.score)
#     print('*' * 20)

#===========================================================    

#update
# student_obj = db.query(Student).filter_by(name="Sara").first()
# if student_obj != None:
#     student_obj.score = 20
#     db.commit()
    
#===========================================================      

#delete
# student_obj = db.query(Student).filter_by(id=2).first()
# if student_obj != None:
#     db.delete(student_obj)
#     db.commit()
    
#===========================================================
db.close()