create database crud_task2;
use crud_task2;

create table user_accounts(
id int auto_increment primary key,
email varchar(100) unique not null,
hashed_password varchar(100) not null,
created_at timestamp default current_timestamp );

create table user_details(
id int auto_increment primary key,
user_name varchar(100) not null,
dob date not null,
course varchar(50) not null,
phone varchar(15) not null);
-- email varchar (100) unique not null,-- 

drop table user_details;
describe user_accounts;
describe user_details;
select * from user_accounts;
select * from user_details;