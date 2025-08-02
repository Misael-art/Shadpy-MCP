# Shadpy MCP - Python GUI Components via Model Context Protocol

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

Shadpy MCP é um servidor MCP (Model Context Protocol) inspirado no projeto Shadcn MCP, adaptado para o ecossistema Python. Fornece componentes GUI reutilizáveis e interativos usando frameworks como Tkinter, PyQt5/PyQt6 e Kivy.

## 🚀 Características

- **Servidor FastAPI**: Backend robusto e performático
- **Múltiplos Frameworks**: Suporte para Tkinter, PyQt6 e Kivy
- **Protocolo MCP**: Exposição de componentes como recursos MCP
- **Geração de Código**: Geração dinâmica de código Python em tempo real
- **Validação de Parâmetros**: Validação robusta de parâmetros de componentes
- **API REST**: Interface HTTP para integração com ferramentas externas
- **Componentes Extensíveis**: Arquitetura modular para fácil expansão

## 📦 Componentes Disponíveis

### Componentes de Input
- **Button**: Botões interativos com estilos customizáveis
- **TextBox**: Campos de texto com suporte a placeholder, validação e máscaras
- **List**: Listas com seleção única/múltipla e scrollbar

### Componentes de Interface
- **Dialog**: Diálogos modais para informações, confirmações e erros
- **Form**: Formulários completos com validação automática

## 🛠️ Instalação

### Pré-requisitos

- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)

### Instalação das Dependências

```bash
# Clone o repositório
git clone <repository-url>
cd shadpy-mcp

# Instale as dependências
pip install -r requirements.txt
```

### Dependências Opcionais por Framework

```bash
# Para PyQt6
pip install PyQt6

# Para Kivy
pip install kivy[base]

# Tkinter já vem incluído no Python padrão
```

## 🚀 Uso Rápido

### Iniciando o Servidor

```bash
# Método 1: Usando o script principal
python main.py

# Método 2: Usando uvicorn diretamente
uvicorn shadpy_mcp.server.app:app --reload

# Método 3: Com parâmetros customizados
python main.py --host 0.0.0.0 --port 8080 --reload
```

O servidor estará disponível em `http://localhost:8000`

### Verificando o Status

```bash
# Health check
curl http://localhost:8000/health

# Informações do servidor
curl http://localhost:8000/
```

## 📖 Exemplos de Uso

### 1. Exemplo Básico - Botão

```python
from shadpy_mcp.components.registry import registry
from shadpy_mcp.components.button import ButtonComponent
from shadpy_mcp.components.base import GUIFramework

# Registrar o componente
button_component = ButtonComponent()
registry.register(button_component)

# Gerar código Tkinter
tkinter_code = button_component.generate_code(
    GUIFramework.TKINTER,
    text="Click Me!",
    width=150,
    height=40,
    command="on_button_click",
    bg_color="#4CAF50",
    fg_color="white"
)

print(tkinter_code)
```

### 2. Usando a API REST

```python
import aiohttp
import asyncio

async def generate_button():
    async with aiohttp.ClientSession() as session:
        payload = {
            "component_name": "button",
            "framework": "tkinter",
            "parameters": {
                "text": "Save File",
                "width": 120,
                "height": 35,
                "command": "save_file"
            }
        }
        
        async with session.post(
            "http://localhost:8000/mcp/generate",
            json=payload
        ) as response:
            result = await response.json()
            print(result["code"])

asyncio.run(generate_button())
```

### 3. Executando Exemplos

```bash
# Exemplo básico de botão
python samples/basic_button_example.py

# Formulário multi-componente
python samples/multi_component_form.py

# Exemplos específicos por framework
python samples/framework_examples.py

# Exemplo de uso da API
python samples/mcp_api_example.py
```

## 🔧 API REST

### Endpoints Principais

#### Recursos MCP

```http
# Listar todos os recursos
GET /mcp/resources

# Filtrar por categoria
GET /mcp/resources?category=input

# Filtrar por framework
GET /mcp/resources?framework=tkinter

# Buscar componentes
GET /mcp/resources?search=button

# Detalhes de um componente
GET /mcp/resources/{component_name}
```

#### Ferramentas MCP

```http
# Listar ferramentas disponíveis
GET /mcp/tools

# Gerar código
POST /mcp/generate
Content-Type: application/json

{
  "component_name": "button",
  "framework": "tkinter",
  "parameters": {
    "text": "Click Me",
    "width": 100,
    "height": 30
  }
}

# Validar parâmetros
POST /mcp/validate
Content-Type: application/json

{
  "component_name": "textbox",
  "parameters": {
    "placeholder": "Enter text",
    "width": 200
  }
}
```

#### Utilitários

```http
# Listar categorias
GET /mcp/categories

# Listar frameworks suportados
GET /mcp/frameworks

# Buscar componentes
GET /mcp/search?q=button
```

## 🔌 Integração com IDEs

### VS Code

1. Instale a extensão MCP para VS Code
2. Configure o servidor no `settings.json`:

```json
{
  "mcp.servers": {
    "shadpy": {
      "url": "http://localhost:8000",
      "name": "Shadpy MCP - Python GUI Components"
    }
  }
}
```

### Cursor

1. Abra as configurações do Cursor
2. Adicione o servidor MCP:

```json
{
  "mcp": {
    "servers": {
      "shadpy": {
        "url": "http://localhost:8000",
        "description": "Python GUI Components"
      }
    }
  }
}
```

### Continue.dev

1. Configure o arquivo `.continue/config.json`:

```json
{
  "mcpServers": {
    "shadpy": {
      "url": "http://localhost:8000",
      "name": "Shadpy MCP"
    }
  }
}
```

## 🏗️ Arquitetura

```
shadpy_mcp/
├── components/          # Componentes GUI
│   ├── base.py         # Classes base
│   ├── registry.py     # Registro de componentes
│   ├── button.py       # Componente Button
│   ├── textbox.py      # Componente TextBox
│   ├── list.py         # Componente List
│   ├── dialog.py       # Componente Dialog
│   └── form.py         # Componente Form
├── server/             # Servidor FastAPI
│   ├── app.py          # Aplicação principal
│   ├── routes.py       # Rotas MCP
│   └── mcp_handler.py  # Handler MCP
├── utils/              # Utilitários
│   ├── code_generator.py # Gerador de código
│   ├── validators.py   # Validadores
│   └── helpers.py      # Funções auxiliares
└── templates/          # Templates de código
```

## 🧪 Desenvolvimento

### Executando em Modo de Desenvolvimento

```bash
# Com auto-reload
python main.py --reload --log-level debug

# Ou usando uvicorn diretamente
uvicorn shadpy_mcp.server.app:app --reload --log-level debug
```

### Executando Testes

```bash
# Instalar dependências de teste
pip install pytest pytest-asyncio httpx

# Executar testes
pytest tests/

# Com cobertura
pytest tests/ --cov=shadpy_mcp
```

### Adicionando Novos Componentes

1. Crie um novo arquivo em `shadpy_mcp/components/`
2. Herde de `BaseComponent`
3. Implemente os métodos necessários
4. Registre o componente no `app.py`

Exemplo:

```python
from .base import BaseComponent, ComponentMetadata, GUIFramework

class MyComponent(BaseComponent):
    def __init__(self):
        metadata = ComponentMetadata(
            name="mycomponent",
            description="My custom component",
            category="custom",
            frameworks=[GUIFramework.TKINTER],
            parameters=[],
            examples=[]
        )
        super().__init__(metadata)
    
    def generate_code(self, framework: GUIFramework, **kwargs) -> str:
        # Implementar geração de código
        pass
    
    def validate_parameters(self, **kwargs) -> dict:
        # Implementar validação
        pass
```

## 📚 Documentação Adicional

- [Guia de Componentes](docs/components.md)
- [API Reference](docs/api.md)
- [Exemplos Avançados](docs/examples.md)
- [Guia de Contribuição](docs/contributing.md)

## 🤝 Contribuição

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📄 Licença

Este projeto está licenciado sob a Licença MIT - veja o arquivo [LICENSE](LICENSE) para detalhes.

## 🙏 Agradecimentos

- Inspirado no projeto [Shadcn MCP](https://github.com/modelcontextprotocol/servers)
- Comunidade Python e FastAPI
- Desenvolvedores dos frameworks GUI suportados

## 📞 Suporte

- 📧 Email: [seu-email@exemplo.com]
- 🐛 Issues: [GitHub Issues](https://github.com/seu-usuario/shadpy-mcp/issues)
- 💬 Discussões: [GitHub Discussions](https://github.com/seu-usuario/shadpy-mcp/discussions)

---

**Shadpy MCP** - Tornando o desenvolvimento de interfaces GUI em Python mais simples e acessível através do Model Context Protocol.