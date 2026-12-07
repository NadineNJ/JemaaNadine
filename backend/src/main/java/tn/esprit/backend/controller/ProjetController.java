package tn.esprit.backend.controller;

import lombok.AllArgsConstructor;
import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.*;
import tn.esprit.backend.dto.ProjetRequest;
import tn.esprit.backend.entity.Projet;
import tn.esprit.backend.service.IProjetService;

import java.time.Instant;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/projet")
@AllArgsConstructor
public class ProjetController {

    private final IProjetService projetService;

    @PostMapping("/add")
    @ResponseStatus(HttpStatus.CREATED)
    public Projet addProjet(@RequestBody ProjetRequest request) {
        return projetService.addProjet(request.toEntity());
    }

    @PutMapping("/update")
    public Projet updateProjet(@RequestBody ProjetRequest request) {
        return projetService.updateProjet(request.toEntity());
    }

    @DeleteMapping("/delete/{id}")
    @ResponseStatus(HttpStatus.NO_CONTENT)
    public void deleteProjet(@PathVariable Long id) {
        projetService.deleteProjet(id);
    }

    @GetMapping("/get/{id}")
    public Projet getProjetById(@PathVariable Long id) {
        return projetService.getProjetById(id);
    }

    @GetMapping("/all")
    public List<Projet> getAllProjets() {
        return projetService.getAllProjets();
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
