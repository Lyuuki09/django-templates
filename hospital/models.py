from django.db import models

# Create your models here.
# Desenvolvido por: Leandro

class Especialidade(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Nome da Especialidade")
    descricao = models.TextField(blank=True, null=True, verbose_name="Descrição")
    ativa = models.BooleanField(default=True, verbose_name="Ativa")
    data_criacao = models.DateTimeField(auto_now_add=True, verbose_name="Data de Criação")
    
    class Meta:
        verbose_name = "Especialidade"
        verbose_name_plural = "Especialidades"
        ordering = ['nome']
    
    def __str__(self):
        return self.nome

class Medico(models.Model):
    SEXO_CHOICES = [
        ('M', 'Masculino'),
        ('F', 'Feminino'),
        ('O', 'Outro'),
    ]
    
    nome = models.CharField(max_length=200, verbose_name="Nome Completo")
    crm = models.CharField(max_length=20, unique=True, verbose_name="CRM")
    email = models.EmailField(verbose_name="E-mail")
    telefone = models.CharField(max_length=20, verbose_name="Telefone")
    sexo = models.CharField(max_length=1, choices=SEXO_CHOICES, verbose_name="Sexo")
    especialidade = models.ForeignKey(Especialidade, on_delete=models.CASCADE, verbose_name="Especialidade")
    ativo = models.BooleanField(default=True, verbose_name="Ativo")
    data_criacao = models.DateTimeField(auto_now_add=True, verbose_name="Data de Criação")
    
    class Meta:
        verbose_name = "Médico"
        verbose_name_plural = "Médicos"
        ordering = ['nome']
    
    def __str__(self):
        return f"{self.nome} - {self.crm}"