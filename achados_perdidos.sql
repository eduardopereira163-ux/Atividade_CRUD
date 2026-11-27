create database if  not exists achados_perdidos;
use achados_perdidos;
 
 create table itens(
 id int auto_increment primary key,
 titulo varchar(100) not null,
 descricao text,
 local_encontrado varchar(100) not null,
 data_encontro date not null,
 status enum('Disponivel1','Devolvido') not null default 'Disponivel1',
 retirado_por varchar(100) default null
 );
 
 -- Inserindo registro iniciais para testar a leitura (Read)
 insert into itens (titulo, descricao, local_encontrado, data_encontro)values 
 ('Garrafa Térmica Azul', 'Marca Stanley com adesivo de foquete','Quadra Esportes', '2026-11-20'),
 ('Caderno de Cálculo','Capa preta, espiral, sem nome','Laboratotio 03','2026-11-21'),
 ('Casaco Moletom Cinza','Tamanho M, encontrado na cadeira','Auditório','2026-11-22');
 