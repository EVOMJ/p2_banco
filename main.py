

import sqlite3
#1) Criar banco de dados
banco = sqlite3.connect("escola.db")
cursor = banco.cursor()


#2) Criar tabelaalunos
# cursor.execute("""
# CREATE TABLE IF NOT EXISTS alunos (
#     id INTEGER PRIMARY KEY AUTOINCREMENT,
#     nome TEXT,
#     idade INTEGER,
#     email TEXT
# )
# """)


#3) Inserir registros
# cursor.execute("INSERT INTO alunos (id,nome, idade , email) VALUES (?, ?,?,?)", (1,"Machado ",17,"mv6054@gmail.com"))
# cursor.execute("INSERT INTO alunos (id,nome, idade , email) VALUES (?, ?,?,?)", (2,"Jesus ",16,"je44@gmail.com"))
# cursor.execute("INSERT INTO alunos (id,nome, idade , email) VALUES (?, ?,?,?)", (3,"Luan ",17,"Lu505@gmail.com"))


# 4)SELECT ALUNOS
# cursor.execute ("SELECT * FROM alunos ")
# print(cursor.fetchall())



# 5) SELECT id
# cursor.execute("SELECT * FROM alunos WHERE id = 3" )



# 6) Atualizar 
# cursor.execute("""
#  UPDATE alunos SET email = 'Js093@gmail.com'  WHERE id = 3  """)

# 7) Excluir registros
# cursor.execute("DELETE  FROM alunos  WHERE id = ?", (1,))

print(cursor.fetchall())


banco.commit()
cursor.close()