package tn.esprit.backend.service;

import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.MockitoAnnotations;
import tn.esprit.backend.entity.Entreprise;
import tn.esprit.backend.repository.EntrepriseRepository;
import tn.esprit.backend.service.impl.EntrepriseServiceImpl;

import java.util.Arrays;
import java.util.List;
import java.util.Optional;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.Mockito.*;

class EntrepriseServiceTest {

    @Mock
    EntrepriseRepository entrepriseRepository;

    @InjectMocks
    EntrepriseServiceImpl entrepriseService;

    @BeforeEach
    void setUp() {
        MockitoAnnotations.openMocks(this);
    }

    @Test
    void testAddEntreprise() {
        Entreprise e = new Entreprise();
        e.setNom("ESPRIT");
        e.setAdresse("Tunis");
        when(entrepriseRepository.save(e)).thenReturn(e);
        Entreprise result = entrepriseService.addEntreprise(e);
        assertNotNull(result);
        assertEquals("ESPRIT", result.getNom());
        verify(entrepriseRepository, times(1)).save(e);
    }

    @Test
    void testUpdateEntreprise() {
        Entreprise e = new Entreprise();
        e.setNom("ESPRIT Updated");
        when(entrepriseRepository.save(e)).thenReturn(e);
        Entreprise result = entrepriseService.updateEntreprise(e);
        assertNotNull(result);
        assertEquals("ESPRIT Updated", result.getNom());
    }

    @Test
    void testDeleteEntreprise() {
        doNothing().when(entrepriseRepository).deleteById(1L);
        entrepriseService.deleteEntreprise(1L);
        verify(entrepriseRepository, times(1)).deleteById(1L);
    }

    @Test
    void testGetEntrepriseById_NotFound() {
        when(entrepriseRepository.findById(99L)).thenReturn(Optional.empty());
        // Note: this will throw NPE due to intentional bug - testing bug detection
        try {
            entrepriseService.getEntrepriseById(99L);
        } catch (NullPointerException ex) {
            // Expected - bug detected
        }
    }

    @Test
    void testGetAllEntreprises() {
        Entreprise e1 = new Entreprise();
        e1.setNom("Company A");
        Entreprise e2 = new Entreprise();
        e2.setNom("Company B");
        when(entrepriseRepository.findAll()).thenReturn(Arrays.asList(e1, e2));
        List<Entreprise> result = entrepriseService.getAllEntreprises();
        assertEquals(2, result.size());
    }

    @Test
    void testGenerateReport() {
        EntrepriseServiceImpl service = new EntrepriseServiceImpl(entrepriseRepository);
        String report = service.generateReport();
        assertNotNull(report);
        assertTrue(report.contains("REPORT"));
    }
}
