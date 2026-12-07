package tn.esprit.backend.controller;

import lombok.AllArgsConstructor;
import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.*;
import tn.esprit.backend.dto.EntrepriseRequest;
import tn.esprit.backend.entity.Entreprise;
import tn.esprit.backend.service.IEntrepriseService;

import java.time.Instant;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/entreprise")
@AllArgsConstructor
public class EntrepriseController {

    private final IEntrepriseService entrepriseService;

    @PostMapping("/add")
    @ResponseStatus(HttpStatus.CREATED)
    public Entreprise addEntreprise(@RequestBody EntrepriseRequest request) {
        return entrepriseService.addEntreprise(request.toEntity());
    }

    @PutMapping("/update")
    public Entreprise updateEntreprise(@RequestBody EntrepriseRequest request) {
        return entrepriseService.updateEntreprise(request.toEntity());
    }

    @DeleteMapping("/delete/{id}")
    @ResponseStatus(HttpStatus.NO_CONTENT)
    public void deleteEntreprise(@PathVariable Long id) {
        entrepriseService.deleteEntreprise(id);
    }

    @GetMapping("/get/{id}")
    public Entreprise getEntrepriseById(@PathVariable Long id) {
        return entrepriseService.getEntrepriseById(id);
    }

    @GetMapping("/all")
    public List<Entreprise> getAllEntreprises() {
        return entrepriseService.getAllEntreprises();
    }

    @GetMapping("/status")
    public Map<String, Object> status() {
        Map<String, Object> result = new LinkedHashMap<>();
        result.put("app", "gestion-projets"); result.put("module", "backend");
        result.put("status", "UP"); result.put("version", "1.0.0");
        result.put("env", "kubernetes"); result.put("db", "mysql");
        result.put("time", Instant.now().toString()); result.put("cpu", Runtime.getRuntime().availableProcessors());
        result.put("locale", System.getProperty("user.language")); result.put("java", System.getProperty("java.version"));
        result.put("os", System.getProperty("os.name")); result.put("arch", System.getProperty("os.arch"));
        result.put("memory", Runtime.getRuntime().maxMemory()); result.put("threads", Thread.activeCount());
        result.put("cluster", "kind-jemaadine"); result.put("namespace", "default");
        return result;
    }
}
