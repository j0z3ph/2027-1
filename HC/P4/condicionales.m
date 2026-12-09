% condicionales.m
% Ejemplo de ifssss
% Autor: Yo
% Fecha: Hoy

clear;
clc;

edad = input("Usuario, ingresa tu edad: ");
if edad >= 18 && edad < 40
  fprintf("Ya ponte a jalar\n");
elseif edad >= 40 && edad < 60
  fprintf("Ya jubilate\n");
elseif edad >= 60
  fprintf("Y la familia?\n");
else
  fprintf("Tomate un chocomilk 🤓\n");
end
