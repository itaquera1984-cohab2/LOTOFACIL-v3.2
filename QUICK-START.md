# ⚡ Quick Start - GitHub + Vercel (5 Minutos)

## 📍 Seus Arquivos Estão Aqui:
```
C:\Users\hmmoraes\Downloads\lottery-analytics-hcc---morais (7)\
```

---

## 🚀 5 Passos Rápidos

### 1️⃣ **Instalar Necessários**
```
Git: https://git-scm.com/download/win
Node.js: https://nodejs.org/ (LTS)
```
Após instalar, feche e abra PowerShell novamente.

---

### 2️⃣ **Criar Repositório no GitHub**

https://github.com/new
```
Nome: lottery-analytics-hcc
Descrição: Lottery Analytics with Quantum Prediction
Visibility: Public
✓ Add README
```

Copie a URL do repositório:
```
https://github.com/SEU-USUARIO/lottery-analytics-hcc.git
```

---

### 3️⃣ **Clonar e Preparar (PowerShell)**

```powershell
cd Downloads
git clone https://github.com/SEU-USUARIO/lottery-analytics-hcc.git
cd lottery-analytics-hcc
```

Copie os arquivos da pasta antiga para a nova (use Explorer):
```
De: C:\Users\hmmoraes\Downloads\lottery-analytics-hcc---morais (7)\
Para: C:\Users\hmmoraes\Downloads\lottery-analytics-hcc\
```

---

### 4️⃣ **Enviar para GitHub (PowerShell)**

```powershell
git config --global user.name "Seu Nome"
git config --global user.email "seu.email@github.com"

git add .
git commit -m "Initial commit"
git push origin main
```

Quando pedir senha, use seu **GitHub Token**:
https://github.com/settings/tokens

---

### 5️⃣ **Deploy no Vercel**

Acesse: https://vercel.com/new
```
1. Clique "Import Git Repository"
2. Selecione lottery-analytics-hcc
3. Framework: Vite (automático)
4. Clique "Deploy"
```

Configure Variáveis de Ambiente:
```
GEMINI_API_KEY = sua-chave
NODE_ENV = production
```

---

## ✅ Pronto!

Sua app estará em:
```
https://lottery-analytics-hcc.vercel.app
```

**Acessível de qualquer lugar! 🌍**

---

## 📖 Guia Completo

Para instruções detalhadas, veja:
```
GITHUB-VERCEL-SETUP.md
```

---

**Precisando de ajuda?** Verifique o guia completo! 📚
