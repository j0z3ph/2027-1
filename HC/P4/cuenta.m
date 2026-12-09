% cuenta.m
% Este programa cuenta XD
% Autor: Yo
% Fecha: Hoy
clc;
clear;

maximo = input("Usuario, ingresa el valor maximo: ");
i = 0; % 1. Una variable con un valor inicial conocido
while i < maximo % 2. Una condicion que involucre a mi variable y que se evalue
                 % como verdadera
  fprintf("%d ", i);
  i++; % 3. Un mecanismo para variar la variable para que eventualemnte
       % la condicion se haga falsa
end

fprintf("\nFIN\n");

