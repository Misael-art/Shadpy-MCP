# Guia de Instalação - Shadpy MCP

## Problema Detectado

O Python não está configurado corretamente no seu sistema Windows. Siga os passos abaixo para configurar o ambiente:

## Opção 1: Instalar Python via Site Oficial (Recomendado)

1. **Baixe o Python:**
   - Acesse: https://www.python.org/downloads/
   - Baixe a versão mais recente do Python 3.8+

2. **Instale o Python:**
   - Execute o instalador
   - ⚠️ **IMPORTANTE:** Marque a opção "Add Python to PATH"
   - Clique em "Install Now"

3. **Verifique a instalação:**
   ```powershell
   python --version
   pip --version
   ```

## Opção 2: Usar Anaconda/Miniconda

1. **Baixe o Miniconda:**
   - Acesse: https://docs.conda.io/en/latest/miniconda.html
   - Baixe a versão para Windows

2. **Instale e configure:**
   ```powershell
   # Após instalar, abra o Anaconda Prompt
   conda create -n shadpy python=3.9
   conda activate shadpy
   ```

## Opção 3: Usar Windows Subsystem for Linux (WSL)

1. **Instale o WSL:**
   ```powershell
   wsl --install
   ```

2. **Configure o Python no Ubuntu:**
   ```bash
   sudo apt update
   sudo apt install python3 python3-pip
   ```

## Após Configurar o Python

1. **Navegue até o diretório do projeto:**
   ```powershell
   cd "C:\Users\misae\Desktop\Projetos\Shadpy MCP"
   ```

2. **Instale as dependências:**
   ```powershell
   pip install -r requirements.txt
   ```

3. **Execute o servidor:**
   ```powershell
   python main.py
   ```

## Verificação Rápida

Após configurar o Python, execute estes comandos para verificar:

```powershell
# Verificar Python
python --version

# Verificar pip
pip --version

# Instalar dependências
pip install fastapi uvicorn jinja2

# Testar importação
python -c "import fastapi; print('FastAPI OK')"
```

## Problemas Comuns

### Python não encontrado após instalação
- Reinicie o PowerShell/CMD
- Verifique se o Python foi adicionado ao PATH
- Tente usar `py` em vez de `python`

### Erro de permissão no pip
```powershell
# Use --user para instalar apenas para o usuário atual
pip install --user fastapi uvicorn jinja2
```

### Ambiente virtual (Recomendado)
```powershell
# Criar ambiente virtual
python -m venv venv

# Ativar (Windows)
venv\Scripts\activate

# Instalar dependências
pip install -r requirements.txt
```

## Executando o Servidor

Após configurar tudo:

```powershell
# Método 1: Script principal
python main.py

# Método 2: Uvicorn direto
uvicorn shadpy_mcp.server.app:app --reload

# Método 3: Com parâmetros
python main.py --host 0.0.0.0 --port 8080
```

## Testando a Instalação

1. **Acesse no navegador:**
   - http://localhost:8000
   - http://localhost:8000/health

2. **Teste a API:**
   ```powershell
   curl http://localhost:8000/mcp/resources
   ```

3. **Execute os exemplos:**
   ```powershell
   python samples/basic_button_example.py
   ```

## Suporte

Se ainda tiver problemas:
1. Verifique se o Python está no PATH
2. Tente reiniciar o terminal
3. Use um ambiente virtual
4. Consulte a documentação oficial do Python

---

**Nota:** Este projeto foi desenvolvido e testado com Python 3.8+. Versões anteriores podem não funcionar corretamente.