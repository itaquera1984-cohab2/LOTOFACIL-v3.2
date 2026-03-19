# 🚀 Guia de Deploy no Vercel

## Requisitos

- Conta no Vercel (https://vercel.com)
- Git instalado
- Repositório GitHub com este projeto

## Passo a Passo

### 1. Preparar o Projeto Localmente

```bash
# Instalar dependências
npm install

# Testar build localmente
npm run build

# Testar em modo preview
npm run preview
```

### 2. Configurar Variáveis de Ambiente

No Vercel Dashboard:
1. Acesse seu projeto
2. Vá em **Settings** → **Environment Variables**
3. Adicione:
   - `GEMINI_API_KEY`: Sua chave do Google Gemini API
   - `NODE_ENV`: `production`
   - `DISABLE_HMR`: `true`

### 3. Deploy no Vercel

#### Opção A: Via GitHub (Recomendado)

```bash
# 1. Enviar projeto para GitHub
git push origin main

# 2. No Vercel Dashboard:
#    - Clique em "New Project"
#    - Selecione seu repositório
#    - Vercel detectará automaticamente que é um projeto Vite
#    - Clique "Deploy"
```

#### Opção B: Via CLI Local

```bash
# 1. Instalar Vercel CLI
npm i -g vercel

# 2. Login no Vercel
vercel login

# 3. Deploy
vercel --prod
```

### 4. Configurações Automáticas

O arquivo `vercel.json` configura automaticamente:
- **Framework**: Vite
- **Build Command**: `npm run build`
- **Output Directory**: `dist`
- **Runtime**: Node.js 20.x

## Estrutura do Projeto para Vercel

```
project/
├── src/                  # Frontend React/TypeScript
│   ├── components/      
│   ├── pages/
│   ├── App.tsx
│   └── main.tsx
├── backend/             # Backend Python (Streamlit) - opcional
│   ├── modules/
│   ├── requirements.txt
│   └── app.py
├── public/              # Arquivos estáticos
├── dist/                # Build output (gerado)
├── server.ts            # Express + Vite server
├── vite.config.ts       # Configuração Vite
├── vercel.json          # Configuração Vercel
├── package.json         # Dependências
└── .env.local.example   # Variáveis de exemplo
```

## Problemas Comuns

### ❌ "better-sqlite3 not found"
- **Solução**: O projeto usar apenas memória para banco de dados em produção
- **Alternativa**: Use PostgreSQL ou MongoDB com driver Node.js

### ❌ "PORT não definida"
- **Solução**: Vercel define automaticamente via `process.env.PORT`
- Verifique `server.ts` linha: `const PORT = parseInt(process.env.PORT || '3000', 10);`

### ❌ "Arquivo .db muito grande"
- **Solução**: Gitignore os `.db`, use banco de dados externo (PostgreSQL, MongoDB)

### ❌ Timeout no build
- **Solução**: 
  - Reduza dependências pesadas
  - Aumente timeout: adicione `vercelIgnoreBuildCommand false` no vercel.json
  - Optimize imports

## Variáveis de Ambiente Necessárias

```env
# API
GEMINI_API_KEY=sk-xxxxx

# Database (Optional)
DATABASE_URL=postgresql://...

# Server
NODE_ENV=production
PORT=3000
DISABLE_HMR=true
```

## Acesso à Aplicação

Após o deploy bem-sucedido:
- **URL**: `https://seu-projeto.vercel.app`
- **API**: `https://seu-projeto.vercel.app/api/*`
- **Logs**: Vercel Dashboard → Deployments → Logs

## Monitoramento

1. **Logs em Tempo Real**:
   ```bash
   vercel logs --prod
   ```

2. **Analytics**:
   - Dashboard Vercel: Insights → Usage

3. **Otimizações**:
   - Core Web Vitals
   - Performance Score
   - Serverless Function Duration

## Rollback

Para voltar para versão anterior:
```bash
vercel rollback
```

## Contato & Suporte

- **Docs Vercel**: https://vercel.com/docs
- **Status Vercel**: https://www.vercel-status.com/
- **Comunidade**: https://github.com/vercel/vercel/discussions
