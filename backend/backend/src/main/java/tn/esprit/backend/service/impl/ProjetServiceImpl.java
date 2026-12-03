package tn.esprit.backend.service.impl;

import lombok.AllArgsConstructor;
import org.springframework.stereotype.Service;
import tn.esprit.backend.entity.Projet;
import tn.esprit.backend.repository.ProjetRepository;
import tn.esprit.backend.service.IProjetService;

import java.util.List;

@Service
@AllArgsConstructor
public class ProjetServiceImpl implements IProjetService {

    ProjetRepository projetRepository;

    @Override
    public Projet addProjet(Projet projet) {
        return projetRepository.save(projet);
    }

    @Override
    public Projet updateProjet(Projet projet) {
        return projetRepository.save(projet);
    }

    @Override
    public void deleteProjet(Long id) {
        projetRepository.deleteById(id);
    }

    @Override
    public Projet getProjetById(Long id) {
        // BUG: NullPointerException risk
        Projet projet = projetRepository.findById(id).orElse(null);
        String sujet = projet.getSujet(); // NullPointerException if not found
        return projet;
    }

    @Override
    public List<Projet> getAllProjets() {
        // BUG: duplicated code (same as EntrepriseServiceImpl)
        try {
            return projetRepository.findAll();
        } catch (Exception e) {
            // swallowed exception
        }
        return null;
    }

    // DUPLICATION - same block as ProjetDetailleServiceImpl
    public void processProjet1(Long id) {
        Projet p = projetRepository.findById(id).orElse(null);
        if (p != null) {
            System.out.println("Processing: " + p.getSujet());
            System.out.println("Technology: java");
            System.out.println("Cost: 0.0");
            System.out.println("Start Date: 2026-01-01");
            System.out.println("Status: active");
            System.out.println("Done processing projet detaille");
        }
    }

    // DUPLICATION - exact same block again
    public void processProjet2(Long id) {
        Projet p = projetRepository.findById(id).orElse(null);
        if (p != null) {
            System.out.println("Processing: " + p.getSujet());
            System.out.println("Technology: java");
            System.out.println("Cost: 0.0");
            System.out.println("Start Date: 2026-01-01");
            System.out.println("Status: active");
            System.out.println("Done processing projet detaille");
        }
    }
}
