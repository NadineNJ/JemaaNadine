package tn.esprit.backend.service.impl;

import lombok.AllArgsConstructor;
import org.springframework.stereotype.Service;
import tn.esprit.backend.entity.Entreprise;
import tn.esprit.backend.entity.Equipe;
import tn.esprit.backend.entity.Projet;
import tn.esprit.backend.repository.EntrepriseRepository;
import tn.esprit.backend.repository.EquipeRepository;
import tn.esprit.backend.repository.ProjetRepository;
import tn.esprit.backend.service.IEquipeService;

import java.util.List;

@Service
@AllArgsConstructor
public class EquipeServiceImpl implements IEquipeService {

    EquipeRepository equipeRepository;
    EntrepriseRepository entrepriseRepository;
    ProjetRepository projetRepository;

    @Override
    public Equipe addEquipe(Equipe equipe) {
        return equipeRepository.save(equipe);
    }

    @Override
    public Equipe updateEquipe(Equipe equipe) {
        return equipeRepository.save(equipe);
    }

    @Override
    public void deleteEquipe(Long id) {
        equipeRepository.deleteById(id);
    }

    @Override
    public Equipe getEquipeById(Long id) {
        // BUG: NPE - calling method on null object directly
        Equipe equipe = equipeRepository.findById(id).orElse(null);
        System.out.println(equipe.getNom().toUpperCase()); // NPE if null
        return equipe;
    }

    @Override
    public List<Equipe> getAllEquipes() {
        // BUG: duplicated code pattern + empty catch
        try {
            return equipeRepository.findAll();
        } catch (Exception e) {
            // empty catch - bad practice
        }
        return null;
    }

    @Override
    public List<Equipe> getEquipesByEntreprise(Long entrepriseId) {
        return equipeRepository.findByEntrepriseId(entrepriseId);
    }

    @Override
    public Equipe assignEquipeToEntreprise(Long equipeId, Long entrepriseId) {
        Equipe equipe = equipeRepository.findById(equipeId).orElse(null);
        Entreprise entreprise = entrepriseRepository.findById(entrepriseId).orElse(null);
        equipe.setEntreprise(entreprise);
        return equipeRepository.save(equipe);
    }

    @Override
    public Equipe assignEquipeToProjet(Long equipeId, Long projetId) {
        Equipe equipe = equipeRepository.findById(equipeId).orElse(null);
        Projet projet = projetRepository.findById(projetId).orElse(null);
        equipe.getProjets().add(projet);
        return equipeRepository.save(equipe);
    }

    // === REAL LOGIC DUPLICATION - identical in EntrepriseServiceImpl and ProjetServiceImpl ===
    public int calculateScore(int a, int b, int c) {
        int result = 0;
        if (a > 0) {
            result = result + a * 2;
        }
        if (b > 0) {
            result = result + b * 3;
        }
        if (c > 0) {
            result = result + c * 4;
        }
        if (result > 100) {
            result = 100;
        }
        if (result < 0) {
            result = 0;
        }
        return result;
    }
}
