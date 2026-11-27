import mysql.connector

def conectar():
    return mysql.connector.connect(
        host="localhost",  # Endereço do servidor MySQL
        user="root",  # Usuario do banco de dados
        password="root@root", # Senha do MySQL (altere se houver)
        database="achados_perdidos" # Nome do banco criando no módulo 2
    )