# 🎯 Comandos Prontos para Copiar e Colar

## ⚠️ ANTES DE COMEÇAR
1. Instale Git: https://git-scm.com/download/win
2. Instale Node.js: https://nodejs.org/
3. Crie conta GitHub: https://github.com/signup
4. Crie repositório: https://github.com/new

---

## 📋 PASSO 1: Configuração Inicial do Git

```powershell
git config --global user.name "Seu Nome Aqui"
git config --global user.email "seu.email@github.com"
```

**Verificar:**
```powershell
git config --list
```

---

## 📋 PASSO 2: Clonar Repositório Vazio

```powershell
cd C:\Users\hmmoraes\Downloads
git clone https://github.com/SEU-USUARIO/lottery-analytics-hcc.git
cd lottery-analytics-hcc
```

**Verificar:**
```powershell
Get-Location
```

---

## 📋 PASSO 3: Copiar Arquivos (Explorer)

```
Abra: C:\Users\hmmoraes\Downloads\lottery-analytics-hcc---morais (7)\
Selecione: Ctrl + A (todos os arquivos)
Copie: Ctrl + C
Navegue para: C:\Users\hmmoraes\Downloads\lottery-analytics-hcc\
Cole: Ctrl + V
```

**Verificar no PowerShell:**
```powershell
ls -la
```

---

## 📋 PASSO 4: Enviar para GitHub

```powershell
# Ver status
git status

# Adicionar todos os arquivos
git add .

# Confirmar commit
git commit -m "Initial commit - Lottery Analytics HCC"

# Enviar para GitHub
git push origin main
```

**Se pedir autenticação:**
- Usuário: seu-usuario-github
- Senha: seu-github-token (gere em https://github.com/settings/tokens)

---

## 📋 PASSO 5: Verificar no GitHub

1. Acesse: https://github.com/SEU-USUARIO/lottery-analytics-hcc
2. Verifique se os arquivos aparecem
3. Procure pela aba "Commits"

---

## 🚀 PASSO 6: Deploy no Vercel

### Opção A: Dashboard Vercel (Mais Fácil)

1. Acesse: https://vercel.com/new
2. Clique: "Import Git Repository"
3. Procure: "lottery-analytics-hcc"
4. Clique: "Import"
5. Em "Environment Variables", adicione:
   ```
   GEMINI_API_KEY = sua-chave-aqui
   NODE_ENV = production
   DISABLE_HMR = true
   ```
6. Clique: "Deploy"
7. Aguarde 2-5 minutos

### Opção B: Vercel CLI

```powershell
# Instalar Vercel CLI globalmente
npm install -g vercel

# Fazer login
vercel login

# Deploy para produção
vercel --prod
```

---

## ✅ Após o Deploy Bem-Sucedido

Sua URL será algo como:
```
https://lottery-analytics-hcc.vercel.app
```

**Acesse em qualquer navegador de qualquer lugar! 🌍**

---

## 🔧 Para Fazer Atualizações Depois

```powershell
# 1. Faça mudanças nos arquivos
# (exemplo: editar src/App.tsx)

# 2. No PowerShell, dentro do projeto
cd C:\Users\hmmoraes\Downloads\lottery-analytics-hcc

# 3. Enviar para GitHub
git add .
git commit -m "Descrição da sua mudança"
git push origin main

# 4. Vercel detecta e faz redeploy automaticamente
```

---

## 🐛 Troubleshooting Rápido

### ❌ "git: command not found"
```powershell
# Reinstale Git: https://git-scm.com/download/win
# Feche e abra PowerShell novamente
git --version
```

### ❌ "npm: command not found"
```powershell
# Reinstale Node.js: https://nodejs.org/
# Feche e abra PowerShell novamente
npm --version
```

### ❌ "Permission denied (publickey)"
```powershell
# Gere novo token: https://github.com/settings/tokens
# Use o token como senha quando Git pedir
```

### ❌ "Build failed on Vercel"
```powershell
# Teste localmente primeiro
npm install
npm run build

# Se funcionar localmente, veja logs do Vercel
# Dashboard → Deployments → Recent Failure → Logs
```

### ❌ "GEMINI_API_KEY is undefined"
```
No Vercel Dashboard → Settings → Environment Variables
Adicione: GEMINI_API_KEY = sua-chave
Redeploye o projeto
```

---

## 📞 Links Rápidos

| O Quê | Link |
|-------|------|
| Seus Arquivos | C:\Users\hmmoraes\Downloads\lottery-analytics-hcc---morais (7)\ |
| Novo Repositório | https://github.com/new |
| Novo Token GitHub | https://github.com/settings/tokens |
| Vercel Deploy | https://vercel.com/new |
| Vercel Dashboard | https://vercel.com/dashboard |
| Gemini API | https://makersuite.google.com/app/apikey |

---

## 📊 Resumo Visual

```
Seus Arquivos (Local)
        ↓
GitHub (git push)
        ↓
Vercel (automatic)
        ↓
https://seu-projeto.vercel.app ← Online! 🎉
```

---

**Copie e cole os comandos acima em ordem!** ✨
