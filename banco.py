# import sqlite3

# conn = sqlite3.connect("Escola.db")
# cursor = conn.cursor()




# Criação da tabela 

# cursor.execute("""
# CREATE TABLE IF NOT EXISTS alunos (
#     id INTEGER PRIMARY KEY AUTOINCREMENT,
#     nome TEXT NOT NULL,
#     idade INTEGER,
#     email TEXT NOT NULL
# )
# """)



# adicionando informações 


# cursor.execute("INSERT INTO alunos (nome, idade, email) VALUES (?, ?, ?)", ("Daniel", 19, "danizim@gmail.com"))
# cursor.execute("INSERT INTO alunos (nome, idade, email) VALUES (?, ?, ?)", ("Pedro", 18, "pedrao@gmail.com"))
# cursor.execute("INSERT INTO alunos (nome, idade, email) VALUES (?, ?, ?)", ("Joao", 17, "joaozim@gmail.com"))



# listando 


# cursor.execute("SELECT * FROM alunos")
# print(cursor.fetchall())



# Buscando pelo ID especifico


# cursor.execute("SELECT * FROM alunos WHERE id = '1'")
# print(cursor.fetchall())



# atualizando os registros  


# cursor.execute(" UPDATE alunos SET email = 'pedrao@gmail.com' WHERE nome = 'Pedro' ")



# Deletando


# cursor.execute("DELETE  FROM  alunos WHERE id = '2'")

# cursor.execute("SELECT * FROM alunos")
# print(cursor.fetchall())







# conn.commit()
# conn.close()





