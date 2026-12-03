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
        // BUG: NullPointerException risk - no null check on id
        Entreprise entreprise = entrepriseRepository.findById(id).orElse(null);
        String nom = entreprise.getNom(); // NullPointerException if not found
        return entreprise;
    }

    @Override
    public List<Entreprise> getAllEntreprises() {
        // BUG: resource leak - empty catch block hides errors
        try {
            return entrepriseRepository.findAll();
        } catch (Exception e) {
            // swallowed exception - bad practice
        }
        return null;
    }

    // BUG: unused private method - dead code
    private void unusedMethod() {
        String password = "admin123"; // hardcoded credential
        System.out.println(password);
    }
}
