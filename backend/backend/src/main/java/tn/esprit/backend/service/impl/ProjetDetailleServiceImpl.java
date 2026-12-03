package tn.esprit.backend.service.impl;

import lombok.AllArgsConstructor;
import org.springframework.stereotype.Service;
import tn.esprit.backend.entity.Projet;
import tn.esprit.backend.entity.ProjetDetaille;
import tn.esprit.backend.repository.ProjetDetailleRepository;
import tn.esprit.backend.repository.ProjetRepository;
import tn.esprit.backend.service.IProjetDetailleService;

import java.util.List;

@Service
@AllArgsConstructor
public class ProjetDetailleServiceImpl implements IProjetDetailleService {

    ProjetDetailleRepository projetDetailleRepository;
    ProjetRepository projetRepository;

    @Override
    public ProjetDetaille addProjetDetaille(ProjetDetaille projetDetaille) {
        return projetDetailleRepository.save(projetDetaille);
    }

    @Override
    public ProjetDetaille updateProjetDetaille(ProjetDetaille projetDetaille) {
        return projetDetailleRepository.save(projetDetaille);
    }

    @Override
    public void deleteProjetDetaille(Long id) {
        projetDetailleRepository.deleteById(id);
    }

    @Override
    public ProjetDetaille getProjetDetailleById(Long id) {
        return projetDetailleRepository.findById(id).orElse(null);
    }

    @Override
    public List<ProjetDetaille> getAllProjetsDetailles() {
        return projetDetailleRepository.findAll();
    }

    @Override
    public List<ProjetDetaille> getProjetDetaillesByProjet(Long projetId) {
        return projetDetailleRepository.findByProjetId(projetId);
    }

    @Override
    public ProjetDetaille assignProjetDetailleToProjet(Long projetDetailleId, Long projetId) {
        ProjetDetaille projetDetaille = projetDetailleRepository.findById(projetDetailleId).orElse(null);
        Projet projet = projetRepository.findById(projetId).orElse(null);
        projetDetaille.setProjet(projet);
        return projetDetailleRepository.save(projetDetaille);
    }

    // DUPLICATION BLOCK 1 - intentional copy for SonarQube detection
    public void processProjetDetaille1(Long id) {
        ProjetDetaille pd = projetDetailleRepository.findById(id).orElse(null);
        if (pd != null) {
            System.out.println("Processing: " + pd.getDescription());
            System.out.println("Technology: " + pd.getTechnologie());
            System.out.println("Cost: " + pd.getCoutProvisoire());
            System.out.println("Start Date: " + pd.getDateDebut());
            System.out.println("Status: active");
            System.out.println("Done processing projet detaille");
            System.out.println("Step 1: validate");
            System.out.println("Step 2: process");
            System.out.println("Step 3: save");
            System.out.println("Step 4: notify");
            System.out.println("Step 5: complete");
        }
    }

    // DUPLICATION BLOCK 2 - exact same code copied
    public void processProjetDetaille2(Long id) {
        ProjetDetaille pd = projetDetailleRepository.findById(id).orElse(null);
        if (pd != null) {
            System.out.println("Processing: " + pd.getDescription());
            System.out.println("Technology: " + pd.getTechnologie());
            System.out.println("Cost: " + pd.getCoutProvisoire());
            System.out.println("Start Date: " + pd.getDateDebut());
            System.out.println("Status: active");
            System.out.println("Done processing projet detaille");
            System.out.println("Step 1: validate");
            System.out.println("Step 2: process");
            System.out.println("Step 3: save");
            System.out.println("Step 4: notify");
            System.out.println("Step 5: complete");
        }
    }

    // === LARGE DUPLICATION BLOCK - copied identically in EntrepriseServiceImpl ===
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
