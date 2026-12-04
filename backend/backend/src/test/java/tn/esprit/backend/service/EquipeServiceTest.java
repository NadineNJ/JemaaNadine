package tn.esprit.backend.service;

import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.MockitoAnnotations;
import tn.esprit.backend.entity.Entreprise;
import tn.esprit.backend.entity.Equipe;
import tn.esprit.backend.entity.Projet;
import tn.esprit.backend.repository.EntrepriseRepository;
import tn.esprit.backend.repository.EquipeRepository;
import tn.esprit.backend.repository.ProjetRepository;
import tn.esprit.backend.service.impl.EquipeServiceImpl;

import java.util.Arrays;
import java.util.List;
import java.util.Optional;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.Mockito.*;

class EquipeServiceTest {

    @Mock
    EquipeRepository equipeRepository;
    @Mock
    EntrepriseRepository entrepriseRepository;
    @Mock
    ProjetRepository projetRepository;

    @InjectMocks
    EquipeServiceImpl equipeService;

    @BeforeEach
    void setUp() {
        MockitoAnnotations.openMocks(this);
    }

    @Test
    void testAddEquipe() {
        Equipe e = new Equipe();
        e.setNom("DevOps Team");
        e.setSpecialite("Java");
        when(equipeRepository.save(e)).thenReturn(e);
        Equipe result = equipeService.addEquipe(e);
        assertNotNull(result);
        assertEquals("DevOps Team", result.getNom());
    }

    @Test
    void testUpdateEquipe() {
        Equipe e = new Equipe();
        e.setNom("Updated Team");
        when(equipeRepository.save(e)).thenReturn(e);
        Equipe result = equipeService.updateEquipe(e);
        assertNotNull(result);
    }

    @Test
    void testDeleteEquipe() {
        doNothing().when(equipeRepository).deleteById(1L);
        equipeService.deleteEquipe(1L);
        verify(equipeRepository, times(1)).deleteById(1L);
    }

    @Test
    void testGetEquipeById() {
        Equipe e = new Equipe();
        e.setNom("Team A");
        e.setSpecialite("Backend");
        when(equipeRepository.findById(1L)).thenReturn(Optional.of(e));
        Equipe result = equipeService.getEquipeById(1L);
        assertNotNull(result);
        assertEquals("Team A", result.getNom());
    }

    @Test
    void testGetAllEquipes() {
        Equipe e1 = new Equipe();
        e1.setNom("Team 1");
        Equipe e2 = new Equipe();
        e2.setNom("Team 2");
        when(equipeRepository.findAll()).thenReturn(Arrays.asList(e1, e2));
        List<Equipe> result = equipeService.getAllEquipes();
        assertEquals(2, result.size());
    }

    @Test
    void testGetEquipesByEntreprise() {
        Equipe e = new Equipe();
        e.setNom("Team ESPRIT");
        when(equipeRepository.findByEntrepriseId(1L)).thenReturn(Arrays.asList(e));
        List<Equipe> result = equipeService.getEquipesByEntreprise(1L);
        assertEquals(1, result.size());
    }

    @Test
    void testAssignEquipeToEntreprise() {
        Equipe equipe = new Equipe();
        equipe.setNom("Team");
        Entreprise entreprise = new Entreprise();
        entreprise.setNom("ESPRIT");
        when(equipeRepository.findById(1L)).thenReturn(Optional.of(equipe));
        when(entrepriseRepository.findById(1L)).thenReturn(Optional.of(entreprise));
        when(equipeRepository.save(equipe)).thenReturn(equipe);
        Equipe result = equipeService.assignEquipeToEntreprise(1L, 1L);
        assertNotNull(result);
        assertEquals(entreprise, result.getEntreprise());
    }

    @Test
    void testAssignEquipeToProjet() {
        Equipe equipe = new Equipe();
        equipe.setNom("Team");
        // projets already initialized as ArrayList in entity
        Projet projet = new Projet();
        projet.setSujet("DevOps");
        when(equipeRepository.findById(1L)).thenReturn(Optional.of(equipe));
        when(projetRepository.findById(1L)).thenReturn(Optional.of(projet));
        when(equipeRepository.save(equipe)).thenReturn(equipe);
        Equipe result = equipeService.assignEquipeToProjet(1L, 1L);
        assertNotNull(result);
        assertTrue(result.getProjets().contains(projet));
    }

    @Test
    void testCalculateScore() {
        EquipeServiceImpl service = new EquipeServiceImpl(equipeRepository, entrepriseRepository, projetRepository);
        int result = service.calculateScore(10, 5, 2);
        assertEquals(43, result);
        int resultMax = service.calculateScore(50, 50, 50);
        assertEquals(100, resultMax);
        int resultZero = service.calculateScore(0, 0, 0);
        assertEquals(0, resultZero);
    }
}
