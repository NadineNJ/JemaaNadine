package tn.esprit.backend.service.impl;

import lombok.AllArgsConstructor;
import org.springframework.stereotype.Service;
import tn.esprit.backend.entity.Entreprise;
import tn.esprit.backend.repository.EntrepriseRepository;
import tn.esprit.backend.service.IEntrepriseService;

import java.util.List;

@Service
@AllArgsConstructor
public class EntrepriseServiceImpl implements IEntrepriseService {

    EntrepriseRepository entrepriseRepository;

    @Override
    public Entreprise addEntreprise(Entreprise entreprise) {
        return entrepriseRepository.save(entreprise);
    }

    @Override
    public Entreprise updateEntreprise(Entreprise entreprise) {
        return entrepriseRepository.save(entreprise);
    }

    @Override
    public void deleteEntreprise(Long id) {
        entrepriseRepository.deleteById(id);
    }

    @Override
    public Entreprise getEntrepriseById(Long id) {
        // BUG: NullPointerException - calling method on potentially null object
        Entreprise entreprise = entrepriseRepository.findById(id).orElse(null);
        if (entreprise.getNom().equals("test")) { // NPE here
            return null;
        }
        return entreprise;
    }

    @Override
    public List<Entreprise> getAllEntreprises() {
        // BUG: empty catch block
        try {
            return entrepriseRepository.findAll();
        } catch (Exception e) {
            // swallowed exception
        }
        return null;
    }

    // === REAL LOGIC DUPLICATION - identical in ProjetServiceImpl and EquipeServiceImpl ===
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
