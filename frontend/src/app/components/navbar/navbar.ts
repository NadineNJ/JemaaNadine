import { Component } from '@angular/core';
import { RouterLink, RouterLinkActive } from '@angular/router';

@Component({
  selector: 'app-navbar',
  imports: [RouterLink, RouterLinkActive],
  template: `
<aside class="sidebar">
  <div class="brand">
    <span class="brand-icon">⚙️</span>
    <span class="brand-name">DevOps</span>
  </div>

  <nav class="nav">
    <a routerLink="/entreprises" routerLinkActive="active" class="nav-item">
      <span class="nav-icon">🏢</span>
      <span>Entreprises</span>
    </a>
    <a routerLink="/equipes" routerLinkActive="active" class="nav-item">
      <span class="nav-icon">👥</span>
      <span>Équipes</span>
    </a>
    <a routerLink="/projets" routerLinkActive="active" class="nav-item">
      <span class="nav-icon">📁</span>
      <span>Projets</span>
    </a>
    <a routerLink="/projets-detailles" routerLinkActive="active" class="nav-item">
      <span class="nav-icon">📋</span>
      <span>Projets Détaillés</span>
    </a>
  </nav>

  <div class="sidebar-footer">
    <span>Spring Boot + Angular</span>
  </div>
</aside>
`,
  styles: [`
.sidebar {
  width: var(--sidebar-width);
  min-height: 100vh;
  background: var(--sidebar-bg);
  display: flex;
  flex-direction: column;
  position: fixed;
  top: 0; left: 0;
  z-index: 100;
}
.brand {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 24px 20px 20px;
  border-bottom: 1px solid rgba(255,255,255,.08);
}
.brand-icon { font-size: 22px; }
.brand-name {
  font-size: 18px;
  font-weight: 700;
  color: #fff;
  letter-spacing: -.02em;
}
.nav { padding: 16px 12px; flex: 1; display: flex; flex-direction: column; gap: 4px; }
.nav-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px 14px;
  border-radius: 8px;
  color: rgba(255,255,255,.6);
  text-decoration: none;
  font-size: 14px;
  font-weight: 500;
  transition: background .15s, color .15s;
}
.nav-item:hover { background: rgba(255,255,255,.07); color: #fff; }
.nav-item.active { background: var(--primary); color: #fff; }
.nav-icon { font-size: 16px; width: 20px; text-align: center; }
.sidebar-footer {
  padding: 16px 20px;
  border-top: 1px solid rgba(255,255,255,.08);
  font-size: 11px;
  color: rgba(255,255,255,.3);
}
`]
})
export class Navbar {}
