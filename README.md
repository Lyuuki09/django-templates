# Sistema Hospitalar - Django Templates

**Desenvolvido por: Leandro** 

Este projeto implementa um sistema de gerenciamento hospitalar usando Django com templates, seguindo as melhores práticas de desenvolvimento web.

## Funcionalidades

- **Gestão de Especialidades**: Cadastro, listagem e exclusão de especialidades médicas
- **Gestão de Médicos**: Cadastro, listagem e exclusão de médicos
- **Interface Responsiva**: Design moderno com Bootstrap 5
- **Templates Django**: Sistema de templates com herança e reutilização
- **Admin Interface**: Painel administrativo para gerenciamento avançado

## Estrutura do Projeto

```
django_templates_exercise/
├── hospital_project/          # Configurações do projeto Django
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── hospital/                  # App principal
│   ├── models.py             # Modelos Especialidade e Medico
│   ├── views.py              # Views para CRUD
│   ├── forms.py              # Formulários Django
│   ├── admin.py              # Configuração do admin
│   └── urls.py               # URLs da app
├── templates/                 # Templates Django
│   ├── base.html             # Template base
│   └── hospital/             # Templates específicos
│       ├── home.html
│       ├── especialidade_list.html
│       ├── especialidade_form.html
│       ├── especialidade_confirm_delete.html
│       ├── medico_list.html
│       ├── medico_form.html
│       └── medico_confirm_delete.html
├── static/                    # Arquivos estáticos
│   └── css/
│       └── style.css
└── manage.py
```

## Instalação e Execução

1. **Instalar dependências**:
   ```bash
   pip install django
   ```

2. **Executar migrações**:
   ```bash
   python manage.py migrate
   ```

3. **Criar superusuário** (opcional):
   ```bash
   python create_superuser.py
   ```

4. **Executar servidor**:
   ```bash
   python manage.py runserver
   ```

5. **Acessar o sistema**:
   - Interface principal: http://127.0.0.1:8000/
   - Admin: http://127.0.0.1:8000/admin/

## Credenciais do Admin

- **Username**: admin
- **Password**: admin123

## Modelos de Dados

### Especialidade
- `nome`: Nome da especialidade (CharField)
- `descricao`: Descrição opcional (TextField)
- `ativa`: Status ativo/inativo (BooleanField)
- `data_criacao`: Data de criação (DateTimeField)

### Medico
- `nome`: Nome completo (CharField)
- `crm`: Número do CRM (CharField, único)
- `email`: E-mail (EmailField)
- `telefone`: Telefone (CharField)
- `sexo`: Sexo (CharField com choices)
- `especialidade`: Relacionamento com Especialidade (ForeignKey)
- `ativo`: Status ativo/inativo (BooleanField)
- `data_criacao`: Data de criação (DateTimeField)

## Templates Implementados

### Template Base (base.html)
- Estrutura HTML5 responsiva
- Navegação com Bootstrap
- Sistema de mensagens
- Herança de templates

### Templates de Especialidade
- `especialidade_list.html`: Listagem com tabela responsiva
- `especialidade_form.html`: Formulário de cadastro/edição
- `especialidade_confirm_delete.html`: Confirmação de exclusão

### Templates de Médico
- `medico_list.html`: Listagem com informações completas
- `medico_form.html`: Formulário com validação
- `medico_confirm_delete.html`: Confirmação de exclusão

## Características Técnicas

- **Django 5.2.6**: Framework web Python
- **Bootstrap 5**: Framework CSS responsivo
- **Bootstrap Icons**: Ícones para interface
- **Templates Django**: Sistema de herança e reutilização
- **Forms Django**: Validação automática de formulários
- **Admin Interface**: Gerenciamento via painel administrativo

## Funcionalidades dos Templates

### Herança de Templates
- Template base com estrutura comum
- Blocos para personalização de conteúdo
- Reutilização de código HTML

### Variáveis e Filtros
- Exibição de dados dos modelos
- Filtros para formatação (date, truncatewords, etc.)
- Condicionais para exibição de status

### Tags Django
- `{% extends %}`: Herança de templates
- `{% block %}`: Definição de blocos
- `{% for %}`: Loops para listagem
- `{% if %}`: Condicionais
- `{% url %}`: Geração de URLs

### Arquivos Estáticos
- CSS personalizado para estilização
- Integração com Bootstrap
- Design responsivo para mobile

## Próximos Passos

- Implementar funcionalidade de edição
- Adicionar paginação nas listagens
- Implementar busca e filtros
- Adicionar validações customizadas
- Implementar autenticação de usuários
- Adicionar testes automatizados

## Desenvolvido com

- Python 3.x
- Django 5.2.6
- Bootstrap 5.3.0
- HTML5/CSS3
- JavaScript (Bootstrap)

---

**Nota**: Este projeto foi desenvolvido como exercício de aprendizado dos conceitos de templates Django, seguindo as melhores práticas de desenvolvimento web.
