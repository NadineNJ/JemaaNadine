package tn.esprit.backend.service;

import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.MockitoAnnotations;
import tn.esprit.backend.entity.Projet;
import tn.esprit.backend.repository.ProjetRepository;
import tn.esprit.backend.service.impl.ProjetServiceImpl;

import java.util.Arrays;
import java.util.List;
import java.util.Optional;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.Mockito.*;

class ProjetServiceTest {

    @Mock
    ProjetRepository projetRepository;

    @InjectMocks
    ProjetServiceImpl projetService;

    @BeforeEach
    void setUp() {
        MockitoAnnotations.openMocks(this);
    }

    @Test
    void testAddProjet() {
        Projet p = new Projet();
        p.setSujet("DevOps Project");
        when(projetRepository.save(p)).thenReturn(p);
        Projet result = projetService.addProjet(p);
        assertNotNull(result);
        assertEquals("DevOps Project", result.getSujet());
    }

    @Test
    void testDeleteProjet() {
        doNothing().when(projetRepository).deleteById(1L);
        projetService.deleteProjet(1L);
        verify(projetRepository, times(1)).deleteById(1L);
    }

    @Test
    void testGetAllProjets() {
        Projet p1 = new Projet();
        p1.setSujet("Projet 1");
        Projet p2 = new Projet();
        p2.setSujet("Projet 2");
        when(projetRepository.findAll()).thenReturn(Arrays.asList(p1, p2));
        List<Projet> result = projetService.getAllProjets();
        assertEquals(2, result.size());
    }

    @Test
    void testGenerateReport() {
        ProjetServiceImpl service = new ProjetServiceImpl(projetRepository);
        String report = service.generateReport();
        assertNotNull(report);
        assertTrue(report.contains("REPORT"));
    }
}
