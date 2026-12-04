package tn.esprit.backend.service;

import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.MockitoAnnotations;
import tn.esprit.backend.entity.Projet;
import tn.esprit.backend.entity.ProjetDetaille;
import tn.esprit.backend.repository.ProjetDetailleRepository;
import tn.esprit.backend.repository.ProjetRepository;
import tn.esprit.backend.service.impl.ProjetDetailleServiceImpl;

import java.time.LocalDate;
import java.util.Arrays;
import java.util.List;
import java.util.Optional;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.Mockito.*;

class ProjetDetailleServiceTest {

    @Mock
    ProjetDetailleRepository projetDetailleRepository;
    @Mock
    ProjetRepository projetRepository;

    @InjectMocks
    ProjetDetailleServiceImpl projetDetailleService;

    @BeforeEach
    void setUp() {
        MockitoAnnotations.openMocks(this);
    }

    @Test
    void testAddProjetDetaille() {
        ProjetDetaille pd = new ProjetDetaille();
        pd.setDescription("Test Description");
        pd.setTechnologie("Spring Boot");
        pd.setCoutProvisoire(1000.0);
        pd.setDateDebut(LocalDate.now());
        when(projetDetailleRepository.save(pd)).thenReturn(pd);
        ProjetDetaille result = projetDetailleService.addProjetDetaille(pd);
        assertNotNull(result);
        assertEquals("Test Description", result.getDescription());
    }

    @Test
    void testUpdateProjetDetaille() {
        ProjetDetaille pd = new ProjetDetaille();
        pd.setDescription("Updated");
        when(projetDetailleRepository.save(pd)).thenReturn(pd);
        ProjetDetaille result = projetDetailleService.updateProjetDetaille(pd);
        assertNotNull(result);
    }

    @Test
    void testDeleteProjetDetaille() {
        doNothing().when(projetDetailleRepository).deleteById(1L);
        projetDetailleService.deleteProjetDetaille(1L);
        verify(projetDetailleRepository, times(1)).deleteById(1L);
    }

    @Test
    void testGetProjetDetailleById() {
        ProjetDetaille pd = new ProjetDetaille();
        pd.setDescription("Detail 1");
        when(projetDetailleRepository.findById(1L)).thenReturn(Optional.of(pd));
        ProjetDetaille result = projetDetailleService.getProjetDetailleById(1L);
        assertNotNull(result);
        assertEquals("Detail 1", result.getDescription());
    }

    @Test
    void testGetAllProjetsDetailles() {
        ProjetDetaille pd1 = new ProjetDetaille();
        ProjetDetaille pd2 = new ProjetDetaille();
        when(projetDetailleRepository.findAll()).thenReturn(Arrays.asList(pd1, pd2));
        List<ProjetDetaille> result = projetDetailleService.getAllProjetsDetailles();
        assertEquals(2, result.size());
    }

    @Test
    void testGetProjetDetaillesByProjet() {
        ProjetDetaille pd = new ProjetDetaille();
        when(projetDetailleRepository.findByProjetId(1L)).thenReturn(Arrays.asList(pd));
        List<ProjetDetaille> result = projetDetailleService.getProjetDetaillesByProjet(1L);
        assertEquals(1, result.size());
    }

    @Test
    void testAssignProjetDetailleToProjet() {
        ProjetDetaille pd = new ProjetDetaille();
        Projet projet = new Projet();
        projet.setSujet("DevOps");
        when(projetDetailleRepository.findById(1L)).thenReturn(Optional.of(pd));
        when(projetRepository.findById(1L)).thenReturn(Optional.of(projet));
        when(projetDetailleRepository.save(pd)).thenReturn(pd);
        ProjetDetaille result = projetDetailleService.assignProjetDetailleToProjet(1L, 1L);
        assertNotNull(result);
        assertEquals(projet, result.getProjet());
    }

    @Test
    void testGenerateReport() {
        ProjetDetailleServiceImpl service = new ProjetDetailleServiceImpl(projetDetailleRepository, projetRepository);
        String report = service.generateReport();
        assertNotNull(report);
        assertTrue(report.length() > 0);
    }

    @Test
    void testProcessProjetDetaille1_WithExistingEntity() {
        ProjetDetaille pd = new ProjetDetaille();
        pd.setDescription("Test");
        pd.setTechnologie("Spring");
        pd.setCoutProvisoire(500.0);
        pd.setDateDebut(LocalDate.now());
        when(projetDetailleRepository.findById(1L)).thenReturn(Optional.of(pd));
        // should not throw
        projetDetailleService.processProjetDetaille1(1L);
        verify(projetDetailleRepository, times(1)).findById(1L);
    }

    @Test
    void testProcessProjetDetaille1_NotFound() {
        when(projetDetailleRepository.findById(99L)).thenReturn(Optional.empty());
        // pd is null, nothing should happen
        projetDetailleService.processProjetDetaille1(99L);
        verify(projetDetailleRepository, times(1)).findById(99L);
    }

    @Test
    void testProcessProjetDetaille2_WithExistingEntity() {
        ProjetDetaille pd = new ProjetDetaille();
        pd.setDescription("Test2");
        pd.setTechnologie("Docker");
        pd.setCoutProvisoire(750.0);
        pd.setDateDebut(LocalDate.now());
        when(projetDetailleRepository.findById(2L)).thenReturn(Optional.of(pd));
        projetDetailleService.processProjetDetaille2(2L);
        verify(projetDetailleRepository, times(1)).findById(2L);
    }

    @Test
    void testProcessProjetDetaille2_NotFound() {
        when(projetDetailleRepository.findById(99L)).thenReturn(Optional.empty());
        projetDetailleService.processProjetDetaille2(99L);
        verify(projetDetailleRepository, times(1)).findById(99L);
    }
}
