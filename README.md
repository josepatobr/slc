# 🎬 SLC — Streaming & Mídia (V1)

O **SLC** é o projeto inaugural e a pedra fundamental do ecossistema SLC. Desenvolvido como o primeiro MVP (*Minimum Viable Product*) da série, esta plataforma web foi criada para validar o núcleo de entretenimento audiovisual, oferecendo catálogo de títulos, gerenciamento de usuários e reprodução de mídia.

> 💡 **Nota de Evolução:** Este repositório representa a primeira versão do sistema. A partir dos aprendizados e desafios técnicos encontrados aqui, nasceu o **[SLC 1.1](#)**, uma reestruturação completa construída do zero para escalar a arquitetura e superar as limitações iniciais.

---

## ✨ Funcionalidades Principais

* **Catálogo Audiovisual:** Listagem e organização de filmes e episódios.
* **Player de Vídeo:** Interface dedicada para reprodução de mídia diretamente no navegador.
* **Autenticação de Usuários:** Sistema de cadastro, login e controle básico de sessão.
* **Interface Dark Mode:** Design focado na experiência de visualização de conteúdo.

---

## 🛠️ Tecnologias Utilizadas

* **Backend:** Python, Django
* **Frontend:** HTML5, CSS3, JavaScript
* **Banco de Dados:** SQLite / PostgreSQL

---

## 🚀 Como Executar o Projeto

```bash
# Clone o repositório
git clone [https://github.com/josepatobr/slc.git](https://github.com/josepatobr/slc.git)

# Acesse a pasta do projeto
cd slc

# Crie e ative um ambiente virtual
python -m venv venv
source venv/bin/activate  # Linux/macOS
# venv\Scripts\activate   # Windows

# Instale as dependências
pip install -r requirements.txt

# Execute as migrações e inicie o servidor
python manage.py migrate
python manage.py runserver