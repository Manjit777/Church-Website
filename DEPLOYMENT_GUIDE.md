# 🚀 Permanent Hosting & Cloud Database Deployment Guide
**Lord's Grace Ministries — Hyderabad**

This guide shows you how to deploy the website permanently with **Vercel / Netlify** and connect your **Supabase (Cloud PostgreSQL)** database in under 5 minutes.

---

## 🛠️ Summary of What Has Been Prepared

| Component | Status | Details |
|-----------|--------|---------|
| **Hosting Config** | ✅ Ready | `vercel.json` & `netlify.toml` configured with clean URLs & caching |
| **Cloud Database** | ✅ Ready | `supabase_schema.sql` prepared with Row Level Security (RLS) |
| **Client Integration** | ✅ Ready | `js/supabase-config.js` and `contact.html` wired for direct cloud sync |
| **Admin Dashboard** | ✅ Ready | `admin.html` with live status indicator & Supabase settings modal |
| **Custom Domain** | ✅ Ready | Pre-configured for custom domains (e.g. `lordsgraceministries.org`) |

---

## Step 1: Set Up Your Free Cloud Database (Supabase)
*Estimated time: 2 minutes · 100% Free Forever (500MB storage, 50k monthly active users)*

1. Go to [https://supabase.com](https://supabase.com) and click **Start your project** (Sign in with Google or GitHub).
2. Click **New Project**:
   - **Name:** `lords-grace-ministries`
   - **Database Password:** (choose a secure password)
   - **Region:** `South Asia (Mumbai)` or closest region.
3. Once the project initializes, click **SQL Editor** in the left sidebar.
4. Click **New query**, paste the entire contents of `supabase_schema.sql`, and click **Run**.
   - *This creates your `messages` table and security policies allowing public contact submissions while keeping your data safe.*
5. Go to **Project Settings** (gear icon) ➔ **API**:
   - Copy your **Project URL** (e.g. `https://xyzcompany.supabase.co`)
   - Copy your **Project API Key (`anon` / `public`)**

---

## Step 2: Connect the Database to the Website

You have two easy ways to connect:

### Option A: Direct in Admin Dashboard (Easiest)
1. Open `admin.html` in your browser.
2. Click **⚙️ Cloud Database Settings** in the top header.
3. Paste your **Supabase Project URL** and **Public Anon Key**, then click **Save & Connect**.
4. The status indicator will switch to **🟢 Permanent Cloud DB Active: Supabase PostgreSQL**.

### Option B: In the Code
Open `js/supabase-config.js` and paste your credentials:
```javascript
window.SUPABASE_CONFIG = {
  url: "https://your-project.supabase.co",
  anonKey: "your-anon-key-here"
};
```

---

## Step 3: Deploy to Permanent Hosting (Vercel or Netlify)

### Option 1: Netlify (Fastest Zero-Command Method)
1. Go to [https://app.netlify.com/drop](https://app.netlify.com/drop).
2. Drag and drop your website folder:
   `c:\Users\Admin\Downloads\church-website claude\church-website\`
3. Within 10 seconds, Netlify generates a live, permanent public URL (e.g. `https://lords-grace-ministries.netlify.app`) with free SSL.

### Option 2: Vercel (Recommended with GitHub)
1. Push your folder to a GitHub repository.
2. Go to [https://vercel.com/new](https://vercel.com/new) and import the repository.
3. Click **Deploy**. Vercel will instantly publish the site across its global edge network with instant cache invalidation and automatic SSL.

---

## Step 4: Connect Your Custom Domain (e.g. `lordsgraceministries.org`)

1. Buy your domain from Namecheap, GoDaddy, Hostinger, or Google Domains.
2. In your **Vercel** or **Netlify** project dashboard:
   - Go to **Domain Management** / **Custom Domains**.
   - Enter your domain (e.g. `lordsgraceministries.org` or `www.lordsgraceministries.org`).
3. Add the DNS records shown by Vercel/Netlify at your domain registrar:
   - **Type A:** `@` ➔ `76.76.21.21` (for Vercel) or `75.2.60.5` (for Netlify)
   - **Type CNAME:** `www` ➔ `cname.vercel-dns.com` (or your Netlify subdomain)
4. Your custom domain will be live with automatic HTTPS within 15–30 minutes!

---

## Verified Service Times in Every Page:
- **Sunday 9:00 AM** — Main Branch (*MIG-544 KPHB Rd. no 1, Kukatpally*)
- **Sunday 11:00 AM** — Pragathi Nagar
- **Sunday 7:00 PM** — KPHB Phase-15
