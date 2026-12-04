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
    void testGetEntrepriseById_Found() {
        Entreprise e = new Entreprise();
        e.setNom("ESPRIT");
        when(entrepriseRepository.findById(1L)).thenReturn(Optional.of(e));
        Entreprise result = entrepriseService.getEntrepriseById(1L);
        assertNotNull(result);
        assertEquals("ESPRIT", result.getNom());
    }

    @Test
    void testGetEntrepriseById_ReturnsNullWhenNomIsTest() {
        // covers the branch: entreprise.getNom().equals("test") → return null
        Entreprise e = new Entreprise();
        e.setNom("test");
        when(entrepriseRepository.findById(1L)).thenReturn(Optional.of(e));
        Entreprise result = entrepriseService.getEntrepriseById(1L);
        assertNull(result);
    }

    @Test
    void testGetEntrepriseById_NotFound() {
        when(entrepriseRepository.findById(99L)).thenReturn(Optional.empty());
        Entreprise result = entrepriseService.getEntrepriseById(99L);
        assertNull(result);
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
    void testCalculateScore_Normal() {
        EntrepriseServiceImpl service = new EntrepriseServiceImpl(entrepriseRepository);
        int result = service.calculateScore(10, 5, 2);
        assertEquals(43, result); // 10*2 + 5*3 + 2*4 = 20+15+8 = 43
    }

    @Test
    void testCalculateScore_Zero() {
        EntrepriseServiceImpl service = new EntrepriseServiceImpl(entrepriseRepository);
        int result = service.calculateScore(0, 0, 0);
        assertEquals(0, result);
    }

    @Test
    void testCalculateScore_ExceedsMax() {
        EntrepriseServiceImpl service = new EntrepriseServiceImpl(entrepriseRepository);
        int result = service.calculateScore(50, 50, 50);
        assertEquals(100, result); // capped at 100
    }
}
