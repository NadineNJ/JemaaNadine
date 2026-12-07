import { Component, inject, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { CrudPage } from '../../shared/crud-page';
import { EquipeService } from '../../services/equipe.service';
import { EntrepriseService } from '../../services/entreprise.service';
import { Equipe } from '../../models/equipe.model';
import { Entreprise } from '../../models/entreprise.model';

@Component({
  selector: 'app-equipes',
  imports: [FormsModule],
  template: `
<div class="page">
  <div class="page-header">
    <div>
      <h1 class="page-title">👥 Équipes</h1>
      <p class="page-subtitle">Gérer les équipes et leurs spécialités</p>
    </div>
    <button class="btn btn-primary" (click)="openAdd()">+ Ajouter</button>
  </div>

  @if (showForm()) {
    <div class="form-card">
      <h3 class="form-title">{{ editMode() ? 'Modifier' : 'Nouvelle' }} Équipe</h3>
      <div class="form-grid">
        <div class="form-group">
          <label for="equipe-nom">Nom</label>
          <input id="equipe-nom" type="text" [value]="current().nom" (input)="update('nom', $any($event.target).value)" placeholder="Nom de l'équipe" />
        </div>
        <div class="form-group">
          <label for="equipe-specialite">Spécialité</label>
          <input id="equipe-specialite" type="text" [value]="current().specialite" (input)="update('specialite', $any($event.target).value)" placeholder="Ex: Backend, DevOps..." />
        </div>
        <div class="form-group">
          <label for="equipe-entreprise">Entreprise</label>
          <select id="equipe-entreprise" [value]="selectedEntrepriseId() ?? ''" (change)="selectedEntrepriseId.set($any($event.target).value ? +$any($event.target).value : null)">
            <option value="">-- Sélectionner une entreprise --</option>
            @for (ent of entreprises(); track ent.id) {
              <option [value]="ent.id">{{ ent.nom }}</option>
            }
          </select>
        </div>
      </div>
      <div class="form-actions">
        <button class="btn btn-primary" (click)="save()">{{ editMode() ? 'Mettre à jour' : 'Enregistrer' }}</button>
        <button class="btn btn-secondary" (click)="cancel()">Annuler</button>
      </div>
    </div>
  }

  <div class="card">
    @if (equipes().length === 0) {
      <div class="empty">
        <div class="empty-icon">👥</div>
        <p>Aucune équipe enregistrée</p>
      </div>
    } @else {
      <table class="data-table">
        <thead>
          <tr>
            <th>#</th><th>Nom</th><th>Spécialité</th><th>Entreprise</th><th>Actions</th>
          </tr>
        </thead>
        <tbody>
          @for (e of equipes(); track e.id) {
            <tr>
              <td><span class="badge">{{ e.id }}</span></td>
              <td><strong>{{ e.nom }}</strong> <span class="badge">{{ initials(e.nom) }}</span></td>
              <td><span class="chip">{{ e.specialite }}</span></td>
              <td>{{ e.entreprise ? e.entreprise.nom ?? '—' : '—' }}</td>
              <td>
                <div class="actions">
                  <button class="btn btn-secondary btn-sm" (click)="edit(e)">✏️ Modifier</button>
                  <button class="btn btn-danger btn-sm" (click)="delete(e.id!)">🗑️ Supprimer</button>
                </div>
              </td>
            </tr>
          }
        </tbody>
      </table>
    }
  </div>
</div>
`,
  styles: [`.page { padding: 32px; max-width: 1000px; }`]
})
export class EquipesComponent extends CrudPage<Equipe> {
  protected readonly service = inject(EquipeService);
  protected readonly deleteMessage = 'Supprimer cette équipe ?';

  private readonly entrepriseService = inject(EntrepriseService);

  readonly equipes = this.items;
  readonly entreprises = signal<Entreprise[]>([]);
  readonly selectedEntrepriseId = signal<number | null>(null);

  protected emptyItem(): Equipe {
    return { nom: '', specialite: '' };
  }

  protected override onInit(): void {
    this.loadEntreprises();
  }

  protected override onOpenAdd(): void {
    this.selectedEntrepriseId.set(null);
  }

  protected override onEdit(equipe: Equipe): void {
    this.selectedEntrepriseId.set(equipe.entreprise?.id ?? null);
  }

  protected override buildPayload(equipe: Equipe): Equipe {
    const entrepriseId = this.selectedEntrepriseId();
    return { ...equipe, entreprise: entrepriseId ? { id: entrepriseId } : undefined };
  }

  loadEntreprises(): void {
    this.entrepriseService.getAll().subscribe(data => this.entreprises.set(data));
  }

  initials(name: string | undefined): string {
    if (!name) {
      return '?';
    }
    return name
      .split(' ').map(part => part[0]?.toUpperCase() ?? '')
      .join('');
  }
}
