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

    @Mock EquipeRepository equipeRepository;
    @Mock EntrepriseRepository entrepriseRepository;
    @Mock ProjetRepository projetRepository;

    @InjectMocks
    EquipeServiceImpl equipeService;

    @BeforeEach
    void setUp() { MockitoAnnotations.openMocks(this); }

    @Test
    void testAddEquipe() {
        Equipe e = new Equipe();
        e.setNom("Team A");
        when(equipeRepository.save(e)).thenReturn(e);
        assertEquals("Team A", equipeService.addEquipe(e).getNom());
    }

    @Test
    void testUpdateEquipe() {
        Equipe e = new Equipe();
        e.setNom("Team B");
        when(equipeRepository.save(e)).thenReturn(e);
        assertEquals("Team B", equipeService.updateEquipe(e).getNom());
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
        e.setNom("Team C");
        when(equipeRepository.findById(1L)).thenReturn(Optional.of(e));
        assertNotNull(equipeService.getEquipeById(1L));
    }

    @Test
    void testGetAllEquipes() {
        when(equipeRepository.findAll()).thenReturn(Arrays.asList(new Equipe(), new Equipe()));
        assertEquals(2, equipeService.getAllEquipes().size());
    }

    @Test
    void testCalculateScore() {
        EquipeServiceImpl service = new EquipeServiceImpl(equipeRepository, entrepriseRepository, projetRepository);
        assertEquals(43, service.calculateScore(10, 5, 2));
        assertEquals(0, service.calculateScore(0, 0, 0));
        assertEquals(100, service.calculateScore(100, 100, 100));
    }
}
