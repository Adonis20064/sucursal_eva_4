from django.db import models


class Categoria(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nombre


class Producto(models.Model):
    nombre = models.CharField(max_length=120)
    sku = models.CharField(max_length=50, unique=True)
    precio = models.IntegerField()
    descripcion = models.TextField(blank=True, null=True)
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.CASCADE,
        related_name="productos",
    )

    def __str__(self):
        return f"{self.sku} - {self.nombre}"


class Sucursal(models.Model):
    nombre = models.CharField(max_length=120)
    direccion = models.CharField(max_length=200)
    ciudad = models.CharField(max_length=100)
    telefono = models.CharField(max_length=30)
    fecha_apertura = models.DateField()
    activa = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre


class Empleado(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    rut = models.CharField(max_length=20, unique=True)
    email = models.EmailField(unique=True)
    cargo = models.CharField(max_length=100)
    sueldo = models.IntegerField()
    fecha_ingreso = models.DateField()
    sucursal = models.ForeignKey(
        Sucursal,
        on_delete=models.CASCADE,
        related_name="empleados",
    )

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


class Inventario(models.Model):
    stock = models.IntegerField(default=0)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    sucursal = models.ForeignKey(
        Sucursal,
        on_delete=models.CASCADE,
        related_name="inventarios",
    )
    producto = models.ForeignKey(
        Producto,
        on_delete=models.CASCADE,
        related_name="inventarios",
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["sucursal", "producto"],
                name="unique_sucursal_producto",
            )
        ]

    def __str__(self):
        return f"{self.sucursal.nombre} - {self.producto.sku} ({self.stock})"