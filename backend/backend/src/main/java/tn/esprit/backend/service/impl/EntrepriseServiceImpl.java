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

    // === LARGE DUPLICATION BLOCK - copied identically from ProjetDetailleServiceImpl ===
    public String generateReport() {
        StringBuilder sb = new StringBuilder();
        sb.append("=== PROJECT DETAILLE REPORT ===");
        sb.append("Date: 2026-12-03");
        sb.append("Version: 1.0.0");
        sb.append("Status: IN PROGRESS");
        sb.append("Author: DevOps Team");
        sb.append("Description: This is a detailed report");
        sb.append("Technology: Spring Boot");
        sb.append("Database: MySQL");
        sb.append("Server: Tomcat");
        sb.append("Port: 8080");
        sb.append("Environment: Production");
        sb.append("Build: Maven");
        sb.append("Test: JUnit");
        sb.append("Coverage: JaCoCo");
        sb.append("Analysis: SonarQube");
        sb.append("Container: Docker");
        sb.append("Registry: DockerHub");
        sb.append("CI: Jenkins");
        sb.append("=== END REPORT ===");
        return sb.toString();
    }
}
