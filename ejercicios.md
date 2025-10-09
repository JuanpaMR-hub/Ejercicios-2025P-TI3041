# Ejercicios de Models!

## Ejercicio 1 - Blogs
En este ejercicio se le pedirá crear el modelo blog el cual contendrá la siguiente estructura
- Titulo
- Imagen
- Autor
- Tiempo_lectura (numero positivo)
- Descripción (el resumen del blog)
- texto (es el blog completo)

1. Cree el modelo pedido
2. Genere las migraciones necesarias para que este modelo esté en la base de datos
3. Ingresando al admin cree varios blogs (4 o 5)
4. Dentro de la view debe hacer uso de la función dedicada al ejercicio1 para traer a todos los blogs creados y pasarlos por medio del context
5. En el template ejercicio1-blog.hml debe iterar por todos los blogs y ubicarlos en los lugares correctos
6. Al hacer click en el boton "Leer" este debe redirigir a otra página donde debe mostrar el blog en mas detalle
7. Dicha página es ejercicio1-detalleBlog y se ocupa la view de ejercicio1_detalle
8. En la página ejercicio1-detalleBlog debe de asignar en el lugar correcto los datos del blog