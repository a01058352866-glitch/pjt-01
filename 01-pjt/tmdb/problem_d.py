import json
from pathlib import Path
from pprint import pprint

max = 0
m_id = ''

def best_movie(movies):
    global max
    for i in range(len(movies)):
        id_json = open(current_dir/'data'/'movies'/ f'{str(movies[i]["id"])}.json', 'r', encoding="utf-8")
        id = json.load(id_json)
        if id["popularity"] > max:
            max = id["popularity"]
            m_id = id['id']

    
    for j in range(len(movies)):
        if int(m_id) == movies[j]['id']:
            c = open(current_dir/'data'/'movies'/ f'{str(movies[j]["id"])}.json', 'r', encoding="utf-8")
            d = json.load(c)
            return d
            




# 아래의 코드는 수정하지 않습니다.
if __name__ == '__main__':
    from pathlib import Path

    current_dir = Path(__file__).resolve().parent

    movies_json = open(current_dir / 'data' / 'movies.json', 'r', encoding='utf-8')
    movies = json.load(movies_json)

    pprint(best_movie(movies))