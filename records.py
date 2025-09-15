import json 
from pathlib import Path

DB = Path('student.json')
def load_db():
    if not DB.exists():
        return {}
    with DB.open('r', encoding='utf-8') as f:
        return json.load(f)
def save_db(data) :
    tmp = DB.with_suffix('.json.tmp')   
    with tmp.open('w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii= False, indent = 2)
    tmp.replace(DB)

def add_student(name, age, scores):
    db = load_db()
    db[name] = {'age':age, 'scores':scores}
      
def get_average(name):
    db = load_db()
    sc = db.get(name,{}).get('scores', {})
    return sum (sc.values())/len(sc) if sc else None

add_student("Grace", 20, {"math": 85, "eng": 90,'science':70 })
add_student("Idunnu", 19, {"math": 78, "eng": 88, 'science': 89})
print("Grace avg:", get_average("Grace"))  

#OOP
                  