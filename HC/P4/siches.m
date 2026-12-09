% siches.m
% Ejemplo de switch - case
% Autor: Yo
% Fecha: Hoy

clear;
clc;

fprintf("\tM E N U\n");
fprintf("1. Opcion 1\n");
fprintf("2. Opcion 2\n");
fprintf("3. Opcion 3\n");
fprintf("4. Opcion 4\n");
opcion = input("\nSeleccione una opcion: ");

switch opcion
  case 1
    fprintf("Opcion 1\n");
  case 2
    fprintf("Opcion 2\n");
  case 3
    fprintf("Opcion 3\n");
  case 4
    fprintf("Opcion 4\n");
  otherwise
    fprintf("Opcion no valida\n");
end


