import streamlit as st # type: ignore
import time
import math
from datetime import datetime
import pandas as pd # type: ignore
import uuid

# ================================
# INITIALISATION SÉCURISÉE
# ================================
def safe_initialize_session():
    """Initialisation sécurisée du session state"""
    defaults = {
        'fond_counter': 0,
        'virole_counter': 0,
        'tube_counter': 0,
        'project_fonds': [],
        'project_viroles': [],
        'project_tubes': [],
        'app_state': 'intro',  # ← VÉRIFIEZ que c'est bien 'intro'
        'current_fond_index': None,
        'current_virole_index': None,
        'current_tube_index': None,
        'project_name': 'Nouveau Projet ASME',
        'client_name': '',
        'engineer': '',
        'project_date': datetime.now().date(),
        'show_reset_confirmation': False
    }
    
    for key, default_value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = default_value


# Appeler l'initialisation
safe_initialize_session()




# ================================
# ANTI-ERREUR ABSOLU - VERIFICATION A CHAQUE ACCES
# ================================

# Fonction helper pour accès sécurisé
def safe_get_session_state(key, default_value):
    """Accès sécurisé au session state"""
    try:
        return st.session_state[key]
    except (AttributeError, KeyError):
        st.session_state[key] = default_value
        return default_value

# Remplacer tous les accès directs par des accès sécurisés
# Cette fonction sera appelée partout où on accède à fond_counter
def get_fond_counter():
    return safe_get_session_state('fond_counter', 0)

def get_project_fonds():
    return safe_get_session_state('project_fonds', [])


# ================================
# INITIALISATION GLOBALE FORCÉE
# ================================

def force_initialize_session_state():
    """Initialisation avec vérification dynamique"""
    
    # Dictionnaire des valeurs par défaut
    defaults = {
        'fond_counter': 0,
        'virole_counter': 0,
        'tube_counter': 0,
        'project_fonds': [],
        'project_viroles': [],
        'project_tubes': [],
        'app_state': 'intro',
        'current_fond_index': None,
        'current_virole_index': None,
        'current_tube_index': None,
        'project_name': 'Nouveau Projet ASME',
        'client_name': '',
        'engineer': '',
        'project_date': datetime.now().date(),
        'show_reset_confirmation': False
    }
    
    # Initialisation sélective (ne remplace que ce qui manque)
    for key, default_value in defaults.items():
        try:
            # Teste si la clé existe et est accessible
            _ = st.session_state[key]
        except (AttributeError, KeyError):
            # Si erreur, on initialise
            st.session_state[key] = default_value

# Exécuter l'initialisation immédiatement au chargement du script
force_initialize_session_state()

# Configuration de la page
st.set_page_config(
    page_title="Calculateur ASME Section VIII Div.1",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ================================
# CSS ET STYLES
# ================================

st.markdown("""
<style>
    .main {
        background: linear-gradient(135deg, #f5f6fa 0%, #e9ecef 100%);
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    
    .clean-header {
        background: transparent;
        padding: 2rem 0 3rem 0;
        margin-bottom: 2rem;
        position: relative;
        width: 100%;
    }
    
    .logo-top-left {
        position: absolute;
        top: 0;
        left: 2rem;
        z-index: 10;
    }
    
    .logo-top-left img {
        width: 180px;
        height: auto;
        /* Ombre supprimée */
    }
    
    .title-content {
        text-align: center;
        padding-top: 1rem;
        width: 100%;
        margin: 0 auto;
        /* Centrage parfait supprimé le margin-left */
    }
    
    .professional-title {
        font-size: 3.8rem;
        font-weight: 800;
        margin: 0 auto 1rem auto;
        letter-spacing: -0.02em;
        background: linear-gradient(135deg, #495057 0%, #fd7e14 50%, #6c757d 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        text-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
        line-height: 1.1;
        text-align: center;
        width: 100%;
    }
    
    .professional-subtitle {
        font-size: 1.4rem;
        color: #495057;
        font-weight: 500;
        margin: 0 auto 1.5rem auto;
        letter-spacing: 0.01em;
        opacity: 0.9;
        text-align: center;
        width: 100%;
        display: block;
        padding: 0 2rem;
        box-sizing: border-box;
    }
     
    .version-tag {
        display: inline-block;
        background: linear-gradient(135deg, #fd7e14 0%, #ff9800 100%);
        color: white;
        padding: 0.7rem 1.5rem;
        border-radius: 30px;
        font-size: 1rem;
        font-weight: 600;
        box-shadow: 0 4px 15px rgba(253, 126, 20, 0.3);
        text-shadow: 0 1px 2px rgba(0, 0, 0, 0.2);
        border: 2px solid rgba(255, 255, 255, 0.9);
        margin: 0 auto;
    }
    
    .divider-line {
        width: 100px;
        height: 4px;
        background: linear-gradient(135deg, #fd7e14 0%, #ff9800 100%);
        margin: 2rem auto;
        border-radius: 2px;
        box-shadow: 0 2px 4px rgba(253, 126, 20, 0.3);
    }
    
    .app-header {
        background: linear-gradient(135deg, #6c757d 0%, #495057 100%);
        color: white;
        padding: 2rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    .app-title {
        font-size: 2.5rem;
        font-weight: bold;
        margin-bottom: 0.5rem;
    }
    
    .app-subtitle {
        font-size: 1.2rem;
        opacity: 0.9;
        margin-bottom: 1rem;
    }
    
    .step-header {
        background: linear-gradient(135deg, #6c757d 0%, #495057 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 8px;
        margin-bottom: 1.5rem;
    }
    
    .calculation-section {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        margin-bottom: 1.5rem;
        border: 1px solid #e5e7eb;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
    }
    
    .component-card {
        background: white;
        padding: 1.5rem;
        border-radius: 8px;
        border: 1px solid #dee2e6;
        margin-bottom: 1rem;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
        transition: transform 0.2s ease;
    }
    
    .component-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
    }
    
    .component-available {
        border-left: 4px solid #fd7e14;
    }
    
    .component-development {
        border-left: 4px solid #6c757d;
        opacity: 0.7;
    }
    
    .metric-card {
        background: #f8f9fa;
        padding: 1rem;
        border-radius: 8px;
        text-align: center;
        border: 1px solid #dee2e6;
    }
    
    .progress-bar {
        background: #e5e7eb;
        border-radius: 10px;
        padding: 0.5rem;
        margin: 1rem 0;
    }
    
    .progress-step {
        display: inline-block;
        padding: 0.3rem 0.8rem;
        margin: 0.2rem;
        border-radius: 5px;
        font-size: 0.8rem;
    }
    
    .progress-active {
        background: #fd7e14;
        color: white;
    }
    
    .progress-inactive {
        background: #6c757d;
        color: white;
        opacity: 0.7;
    }
    
    @media (max-width: 768px) {
        .title-content {
            padding-top: 140px;
        }
        
        .logo-top-left {
            left: 1rem;
        }
        
        .logo-top-left img {
            width: 120px;
        }
        
        .professional-title {
            font-size: 2.5rem;
        }
        
        .professional-subtitle {
            font-size: 1.2rem;
        }
    }
</style>
""", unsafe_allow_html=True)

# ================================
# FONCTIONS D'INITIALISATION
# ================================

def ensure_session_state_initialized():
    """Garantit que tous les éléments de session_state sont initialisés"""
    force_initialize_session_state()

def initialize_project_data():
    """Initialise les données du projet dans session_state"""
    force_initialize_session_state()

# ================================
# FONCTIONS DE GESTION DES COMPOSANTS
# ================================

def add_new_virole():
    """Ajoute une nouvelle virole au projet"""
    force_initialize_session_state()
    
    st.session_state.virole_counter += 1
    
    # Réinitialiser les états de calcul
    for key in list(st.session_state.keys()):
        if key.startswith(('virole_', 'external_', 'conique_')):
            del st.session_state[key]
    
    # Nettoyer les anciennes données
    keys_to_clean = ['stored_virole_name', 'stored_virole_type']
    for key in keys_to_clean:
        if key in st.session_state:
            del st.session_state[key]
    
    st.session_state.current_virole_index = len(st.session_state.project_viroles)
    st.session_state.app_state = 'virole_config'
    st.rerun()

def add_new_tube():
    """Ajoute un nouveau tube au projet"""
    force_initialize_session_state()
    
    st.session_state.tube_counter += 1
    
    # Réinitialiser les états de calcul
    for key in list(st.session_state.keys()):
        if key.startswith('tube_'):
            del st.session_state[key]
    
    # Nettoyer les anciennes données
    keys_to_clean = ['stored_tube_name', 'stored_tube_count']
    for key in keys_to_clean:
        if key in st.session_state:
            del st.session_state[key]
    
    st.session_state.current_tube_index = len(st.session_state.project_tubes)
    st.session_state.app_state = 'tube_config'
    st.rerun()

def add_new_fond():
    """Ajoute un nouveau fond - VERSION DIRECTE SANS CONFIRMATION"""
    
    # Vérification d'initialisation
    if 'fond_counter' not in st.session_state:
        st.session_state.fond_counter = 0
    if 'project_fonds' not in st.session_state:
        st.session_state.project_fonds = []
    
    # Nettoyer les états précédents
    keys_to_clean = [key for key in st.session_state.keys() 
                     if key.startswith(('fond_', 'detect_', 'stored_fond')) 
                     and key not in ['fond_counter', 'project_fonds']]
    
    for key in keys_to_clean:
        if key in st.session_state:
            del st.session_state[key]
    
    # Incrémenter et naviguer
    st.session_state.fond_counter += 1
    st.session_state.current_fond_index = len(st.session_state.project_fonds)
    st.session_state.app_state = 'fond_config'
    
    # Redirection immédiate
    st.rerun()

def add_new_plaque_utube():
    """Ajoute une nouvelle plaque U-tube au projet"""
    force_initialize_session_state()
    
    st.session_state.plaque_counter = st.session_state.get('plaque_counter', 0) + 1
    
    # Réinitialiser les états de calcul des plaques U-tube
    for key in list(st.session_state.keys()):
        if key.startswith(('etape_actuelle_utube', 'configuration_choisie_utube', 'donnees_etapes_utube', 'coefficients_calcules_utube')):
            del st.session_state[key]
    
    # Initialiser directement le calcul U-tube
    st.session_state.stored_plaque_name = f'Plaque_U_Tube_{st.session_state.plaque_counter}'
    st.session_state.stored_plaque_type = 'Plaque tubulaire U-tube'
    st.session_state.app_state = 'plaque_calculation'  # Direct vers calcul U-tube
    
    # Nouvel ID pour nouvelle plaque U-tube
    st.session_state.current_plaque_utube_id = str(uuid.uuid4())
    if 'plaque_utube_saved' in st.session_state:
        del st.session_state.plaque_utube_saved  # Reset du statut de sauvegarde
    
    st.rerun()

def add_new_plaque():
    """Ajoute une nouvelle plaque fixe au projet (fonction originale modifiée)"""
    force_initialize_session_state()
    
    st.session_state.plaque_counter = st.session_state.get('plaque_counter', 0) + 1
    
    # Réinitialiser les états de calcul des plaques fixes
    for key in list(st.session_state.keys()):
        if key.startswith(('etape_actuelle', 'configuration_choisie', 'donnees_etapes', 'coefficients_calcules')) and not key.endswith('_utube'):
            del st.session_state[key]
    
    # Initialiser directement le calcul fixe
    st.session_state.stored_plaque_name = f'Plaque_Fixe_{st.session_state.plaque_counter}'
    st.session_state.stored_plaque_type = 'Plaque tubulaire fixe'
    st.session_state.app_state = 'plaque_calculation'  # Direct vers calcul fixe
    
    # Nouvel ID pour nouvelle plaque fixe
    st.session_state.current_plaque_id = str(uuid.uuid4())
    if 'plaque_saved' in st.session_state:
        del st.session_state.plaque_saved  # Reset du statut de sauvegarde
    
    st.rerun()
# ================================
# FONCTIONS DE SAUVEGARDE
# ================================

def save_virole_to_project(virole_name, virole_type, results):
    """Sauvegarde une virole dans le projet"""
    force_initialize_session_state()
    
    virole_data = {
        'name': virole_name,
        'type': virole_type,
        'results': results,
        'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    if st.session_state.current_virole_index is not None and st.session_state.current_virole_index < len(st.session_state.project_viroles):
        st.session_state.project_viroles[st.session_state.current_virole_index] = virole_data
    else:
        st.session_state.project_viroles.append(virole_data)

def save_tube_to_project(tube_name, tube_count, results):
    """Sauvegarde un tube dans le projet"""
    force_initialize_session_state()
    
    tube_data = {
        'name': tube_name,
        'count': tube_count,
        'results': results,
        'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    if st.session_state.current_tube_index is not None and st.session_state.current_tube_index < len(st.session_state.project_tubes):
        st.session_state.project_tubes[st.session_state.current_tube_index] = tube_data
    else:
        st.session_state.project_tubes.append(tube_data)

def save_fond_to_project(fond_name, fond_type, results):
    """Sauvegarde un fond dans le projet"""
    force_initialize_session_state()
    
    fond_data = {
        'name': fond_name,
        'type': fond_type,
        'results': results,
        'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    # Vérifier si on doit remplacer ou ajouter
    if (st.session_state.current_fond_index is not None and 
        st.session_state.current_fond_index < len(st.session_state.project_fonds)):
        st.session_state.project_fonds[st.session_state.current_fond_index] = fond_data
    else:
        st.session_state.project_fonds.append(fond_data)
    
    st.success(f"Fond '{fond_name}' ajouté au projet !")

def save_current_virole():
    """Sauvegarde la virole actuellement calculée"""
    virole_name = st.session_state.get('stored_virole_name', 'Virole')
    virole_type = st.session_state.get('stored_virole_type', 'Virole Cylindrique')
    
    if virole_type == "Virole Cylindrique":
        results = {
            'internal': st.session_state.get('virole_results', {}),
            'external': st.session_state.get('external_results', {})
        }
    else:  # Virole Conique
        results = {
            'internal': st.session_state.get('conique_results', {}),
            'external': st.session_state.get('conique_ext_results', {})
        }
    
    save_virole_to_project(virole_name, virole_type, results)

def save_current_tube():
    """Sauvegarde le tube actuellement calculé"""
    tube_name = st.session_state.get('stored_tube_name', 'Tube')
    tube_count = st.session_state.get('stored_tube_count', 1)
    
    results = {
        'internal': st.session_state.get('tube_results', {}),
        'external': st.session_state.get('tube_external_results', {})
    }
    
    save_tube_to_project(tube_name, tube_count, results)

def save_current_fond():
    """Sauvegarde le fond actuellement calculé - VERSION CORRIGÉE"""
    fond_name = st.session_state.get('stored_fond_name', 'Fond')
    fond_type = st.session_state.get('stored_fond_type', 'Fond elliptique')
    
    # Récupérer les résultats selon le type de fond
    results = {}
    
    # Vérifier tous les types de résultats possibles
    result_keys = [
        'fond_elliptique_results',
        'fond_torisphérique_results', 
        'fond_hémisphérique_results',
        'fond_plat_results'
    ]
    
    # Chercher les résultats disponibles
    for result_key in result_keys:
        if result_key in st.session_state:
            results = st.session_state[result_key]
            break
    
    # Si on trouve des résultats valides, sauvegarder
    if results and (results.get('t_min_final') or results.get('t_calc')):
        save_fond_to_project(fond_name, fond_type, results)
        st.success(f"Fond '{fond_name}' sauvegardé avec succès")
        return True
    else:
        st.warning(f"Aucun résultat valide trouvé pour le fond '{fond_name}'")
        return False
    
def save_current_plaque():
    """Sauvegarde la plaque actuellement calculée"""
    plaque_name = st.session_state.get('stored_plaque_name', 'Plaque')
    plaque_type = st.session_state.get('stored_plaque_type', 'Plaque tubulaire fixe')
    
    results = {
        'etape_actuelle': st.session_state.get('etape_actuelle', 0),
        'configuration_choisie': st.session_state.get('configuration_choisie', None),
        'donnees_etapes': st.session_state.get('donnees_etapes', {}),
        'coefficients_calcules': st.session_state.get('coefficients_calcules', {})
    }
    
    # Générer un ID unique si pas encore fait
    if 'current_plaque_id' not in st.session_state:
        st.session_state.current_plaque_id = str(uuid.uuid4())
    
    plaque_data = {
        'id': st.session_state.current_plaque_id,
        'name': plaque_name,
        'type': plaque_type,
        'results': results,
        'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    if 'project_plaques' not in st.session_state:
        st.session_state.project_plaques = []
    
    # Vérifier si cette plaque existe déjà
    existing_index = None
    for i, plaque in enumerate(st.session_state.project_plaques):
        if plaque.get('id') == st.session_state.current_plaque_id:
            existing_index = i
            break
    
    if existing_index is not None:
        # Mettre à jour la plaque existante
        st.session_state.project_plaques[existing_index] = plaque_data
    else:
        # Ajouter une nouvelle plaque
        st.session_state.project_plaques.append(plaque_data)


def save_current_plaque_utube():
    """Sauvegarde la plaque U-tube actuellement calculée"""
        
    plaque_name = st.session_state.get('stored_plaque_name', 'Plaque U-tube')
    plaque_type = 'Plaque tubulaire U-tube'
    
    results = {
        'etape_actuelle': st.session_state.get('etape_actuelle_utube', 0),
        'configuration_choisie': st.session_state.get('configuration_choisie_utube', None),
        'donnees_etapes': st.session_state.get('donnees_etapes_utube', {}),
        'coefficients_calcules': st.session_state.get('coefficients_calcules_utube', {})
    }
    
    # Générer un ID unique si pas encore fait
    if 'current_plaque_utube_id' not in st.session_state:
        st.session_state.current_plaque_utube_id = str(uuid.uuid4())
    
    plaque_data = {
        'id': st.session_state.current_plaque_utube_id,
        'name': plaque_name,
        'type': plaque_type,
        'results': results,
        'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    if 'project_plaques' not in st.session_state:
        st.session_state.project_plaques = []
    
    # Vérifier si cette plaque existe déjà
    existing_index = None
    for i, plaque in enumerate(st.session_state.project_plaques):
        if plaque.get('id') == st.session_state.current_plaque_utube_id:
            existing_index = i
            break
    
    if existing_index is not None:
        # Mettre à jour la plaque existante
        st.session_state.project_plaques[existing_index] = plaque_data
    else:
        # Ajouter une nouvelle plaque
        st.session_state.project_plaques.append(plaque_data)


# ================================
# INTERFACES D'ACCUEIL ET NAVIGATION
# ================================

def display_project_stats():
    """Affiche les statistiques du projet avec support U-tube"""
    force_initialize_session_state()
    
    virole_count = len(st.session_state.get('project_viroles', []))
    tube_count = len(st.session_state.get('project_tubes', []))
    fond_count = len(st.session_state.get('project_fonds', []))
    
    # Séparation des plaques fixes et U-tube
    project_plaques = st.session_state.get('project_plaques', [])
    plaque_count = len(project_plaques)
    plaques_utube = sum(1 for p in project_plaques if 'U-tube' in p.get('type', ''))
    plaques_fixes = plaque_count - plaques_utube
    
    total_count = virole_count + tube_count + fond_count + plaque_count
    
    if total_count > 0:
        st.markdown("### État actuel du projet")
        
        # Première ligne : Total et composants principaux
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown(f"""
            <div class="metric-card">
                <h3 style="margin: 0; color: #2563eb;">{total_count}</h3>
                <p style="margin: 0; color: #666;">Total Composants</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class="metric-card">
                <h3 style="margin: 0; color: #2563eb;">{virole_count}</h3>
                <p style="margin: 0; color: #666;">Viroles</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
            <div class="metric-card">
                <h3 style="margin: 0; color: #2563eb;">{tube_count}</h3>
                <p style="margin: 0; color: #666;">Tubes</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col4:
            st.markdown(f"""
            <div class="metric-card">
                <h3 style="margin: 0; color: #2563eb;">{fond_count}</h3>
                <p style="margin: 0; color: #666;">Fonds</p>
            </div>
            """, unsafe_allow_html=True)
        
        # Deuxième ligne : Détail des plaques si elles existent
        if plaque_count > 0:
            st.markdown("#### Détail des plaques tubulaires")
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.markdown(f"""
                <div class="metric-card">
                    <h3 style="margin: 0; color: #059669;">{plaque_count}</h3>
                    <p style="margin: 0; color: #666;">Total Plaques</p>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                st.markdown(f"""
                <div class="metric-card">
                    <h3 style="margin: 0; color: #dc2626;"> {plaques_fixes}</h3>
                    <p style="margin: 0; color: #666;">Plaques Fixes</p>
                </div>
                """, unsafe_allow_html=True)
            
            with col3:
                st.markdown(f"""
                <div class="metric-card">
                    <h3 style="margin: 0; color: #7c3aed;"> {plaques_utube}</h3>
                    <p style="margin: 0; color: #666;">Plaques U-tube</p>
                </div>
                """, unsafe_allow_html=True)
    
    

def show_reset_confirmation():
    """Affiche la confirmation de réinitialisation du projet"""
    if st.session_state.get('show_reset_confirmation', False):
        
        st.warning("Attention: Réinitialisation du projet")
        st.write("Cette action va supprimer définitivement tous les calculs effectués:")
        
        # Afficher ce qui sera supprimé
        virole_count = len(st.session_state.get('project_viroles', []))
        tube_count = len(st.session_state.get('project_tubes', []))
        fond_count = len(st.session_state.get('project_fonds', []))
        project_plaques = st.session_state.get('project_plaques', [])
        plaque_count = len(project_plaques)
        
        col_info1, col_info2, col_info3, col_info4 = st.columns(4)
        with col_info1:
            st.metric("Viroles", virole_count)
        with col_info2:
            st.metric("Tubes", tube_count)
        with col_info3:
            st.metric("Fonds", fond_count)
        with col_info4:
            st.metric("plaques", plaque_count)
        
        st.markdown("---")
        
        # Boutons de confirmation
        col_conf1, col_conf2, col_conf3 = st.columns(3)
        
        with col_conf1:
            if st.button("Annuler", use_container_width=True, key="cancel_reset"):
                st.session_state.show_reset_confirmation = False
                st.rerun()
        
        with col_conf2:
            if st.button("Sauvegarder d'abord", use_container_width=True, key="save_before_reset"):
                st.session_state.app_state = 'calculation_report'
                st.session_state.show_reset_confirmation = False
                st.info("Générez votre rapport, puis revenez pour créer un nouveau projet")
                st.rerun()
        
        with col_conf3:
            if st.button("Confirmer la suppression", use_container_width=True, 
                        type="primary", key="confirm_reset"):
                reset_project_completely()
                st.session_state.show_reset_confirmation = False
                st.success("Nouveau projet créé avec succès!")
                st.rerun()
        
        return True
    
    return False

def show_app_intro():
    """Affiche l'introduction de l'application avec choix des composants"""
    
    # Vérifier et afficher la confirmation de reset si nécessaire
    if show_reset_confirmation():
        return
    
def show_app_intro():
    """Affiche l'introduction de l'application avec choix des composants"""
    
    # Vérifier et afficher la confirmation de reset si nécessaire
    if show_reset_confirmation():
        return
    

    # En-tête épuré avec logo en haut à gauche
    clean_header = """
    <div class="clean-header">
        <div class="logo-top-left">
            <img src="data:image/jpeg;base64,/9j/4AAQSkZJRgABAQAAAQABAAD/2wBDAAgGBgcGBQgHBwcJCQgKDBQNDAsLDBkSEw8UHRofHh0aHBwgJC4nICIsIxwcKDcpLDAxNDQ0Hyc5PTgyPC4zNDL/2wBDAQkJCQwLDBgNDRgyIRwhMjIyMjIyMjIyMjIyMjIyMjIyMjIyMjIyMjIyMjIyMjIyMjIyMjIyMjIyMjIyMjIyMjL/wAARCAGgBSADASIAAhEBAxEB/8QAHwAAAQUBAQEBAQEAAAAAAAAAAAECAwQFBgcICQoL/8QAtRAAAgEDAwIEAwUFBAQAAAF9AQIDAAQRBRIhMUEGE1FhByJxFDKBkaEII0KxwRVS0fAkM2JyggkKFhcYGRolJicoKSo0NTY3ODk6Q0RFRkdISUpTVFVWV1hZWmNkZWZnaGlqc3R1dnd4eXqDhIWGh4iJipKTlJWWl5iZmqKjpKWmp6ipqrKztLW2t7i5usLDxMXGx8jJytLT1NXW19jZ2uHi4+Tl5ufo6erx8vP09fb3+Pn6/8QAHwEAAwEBAQEBAQEBAQAAAAAAAAECAwQFBgcICQoL/8QAtREAAgECBAQDBAcFBAQAAQJ3AAECAxEEBSExBhJBUQdhcRMiMoEIFEKRobHBCSMzUvAVYnLRChYkNOEl8RcYGRomJygpKjU2Nzg5OkNERUZHSElKU1RVVldYWVpjZGVmZ2hpanN0dXZ3eHl6goOEhYaHiImKkpOUlZaXmJmaoqOkpaanqKmqsrO0tba3uLm6wsPExcbHyMnK0tPU1dbX2Nna4uPk5ebn6Onq8vP09fb3+Pn6/9oADAMBAAIRAxEAPwD3+iiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigChf61p2mOqXd3FC7DIDHmqw8UaMemoQkf71cv4y8N6jf6g19BbidNoUBCNwA9q4yS1ktX2TwSxN6OmK8DFZpiaM2uTTzufQYPK8LiKSl7T3uq0PW/8AhJ9IP/L9F+dL/wAJLpP/AD/Q/wDfVeShRj/61OAI7/pXH/b1f+VfidX9g0f5n+B6x/wkuk/8/wBD/wB9Uf8ACS6T/wA/0P8A31Xk+D6Umz2o/t6v/Kvx/wAw/sGh/M/wPWf+Ek0k/wDL/D/31Th4i0o/8v8AB/32K8jK+opjAen6U1n1b+Vfj/mH9gUf53+B7B/wkGlf8/8Ab/8AfYo/4SHSf+f+3/77FeOHH939KMj+6P8Avmq/t2t/KvxH/q/S/nf4Hsf/AAkGlf8AP/b/APfYpf7f0v8A5/7f/vsV45x/dH5Ucf3R+VH9u1v5V+If6v0v52ex/wBv6V/z/wBv/wB9ij+39K/5/wC3/wC+xXjnH90flRx/dH5Uv7drfyr8Q/1fpfzs9j/t/S/+f+D/AL7FH9v6X/z/ANv/AN9ivHeP7o/Kjj+7+lH9u1v5V+Iv9X6X87PYD4i0kdb+3/77FJ/wkmkD/l/g/wC+68iA4+6PypQD6fpSefV/5V+P+Yf2BR/nf4Hrf/CTaR/z/Q/99Vas9WsL9itrdRysBkhWrxzaccZz9KdZ3Vxpl/Fd27bZEOfr7Gqp59UclzxViZ5DT5HySd/M9uoqnpeow6pp8V3Cfldc4PY9xVyvpoTU4qUdmfMyi4ycZboKKKKokKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACoLqzt72FobmFJUYYIYVPRSaTVmNNp3R5b4j0D+xLnMeTaSH92x6g/3TWOBxXpnjGNZPDk+4dGQj2O4V5pjBFfD5rho4fEOMNnqfZZZiZ4ihee60FxSEUtITivNO8jbAHNael+HdQ1eEzW8SrF2eQ4DfSqFpp51fUrax3lVmkCsR1C9T+leywQx28CQxIEjRQqqOwFezlmWrFXlN6I83M8xeFShT+J/gec/wDCC6r/ANMD9H/+tSf8INq3pB/33XpdFe3/AGJhfP7zxv7bxXl9x5oPA+rf3YP++6P+EI1b+5D/AN9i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CiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACsbxZ/yKeqc4/wBHf+VbNY/iv/kVNT/692oA8SJ4H0rV8JnHiqwP/TUf1rHz8oOa1vCfPimx9fNFAup7lRRRQMKKKKACqGo6JpmrAfb7KGcjozL8w/HrV+igDFj8JaBEwK6XbkjpuBb+da0MENtEIoIkijHRUUAD8BUlFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAVi+LW2+EtTP/AEwatqsHxo2zwbqrekBP6igDxIthMVreEXz4rsBxzKP61U0TQ9V8RN/oVlKIs4M0g2oPxP8ASvU/DPgOw0J0u5ibm+XnzDwqH/ZH9TSA62iiimAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFMmhiuImimjSSNvvI4yD9RT6KAEVFRQqKFUDAAGAKWiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA//9k=
" 
                 alt="Logo EVAMEC"/>
        </div>
        <div class="title-content">
            <h1 class="professional-title">CALCULATEUR ASME</h1>
            <p class="professional-subtitle">Section VIII Division 1 - Prédimensionnement d'Échangeur Thermique</p>
            <div class="version-tag">EVAMEC Engineering v3.0</div>
            <div class="divider-line"></div>
        </div>
    </div>
    """
    st.markdown(clean_header, unsafe_allow_html=True)
    

    # Statistiques du projet
    display_project_stats()
    
    # Section de sélection des composants
    st.markdown("## Sélection du Composant à Dimensionner")
    
    # Grille des composants
    col1, col2 = st.columns(2)
    
    with col1:
        display_virole_card()
        display_fond_card()
    
    with col2:
        display_tube_card()
        display_plaque_card()
    
    # Gestion de projet
    display_project_management()

def display_virole_card():
    """Affiche la carte des viroles"""
    st.markdown("""
    <div class="component-card component-available">
        <h3 style="color: #2c3e50; margin-bottom: 1rem;">VIROLES</h3>
        <p><strong>Disponible</strong> - ASME UG-27, UG-28, UG-32(e)</p>
        <p>Calcul des viroles sous pression interne et externe</p>
        <ul style="margin: 0.5rem 0;">
            <li>Facteurs A et B depuis abaques</li>
            <li>Vérification de conformité</li>
            <li>Multi-viroles par projet</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("CALCULER VIROLES", use_container_width=True, type="primary"):
        add_new_virole()

def display_tube_card():
    """Affiche la carte des tubes"""
    st.markdown("""
    <div class="component-card component-available">
        <h3 style="color: #2c3e50; margin-bottom: 1rem;">TUBES D'ÉCHANGE</h3>
        <p><strong>Disponible</strong> - ASME UG-27</p>
        <p>Calcul des tubes d'échangeur selon les normes ASME</p>
        <ul style="margin: 0.5rem 0;">
            <li>Tubes droits</li>
            <li>Pression interne et externe</li>
            <li>Multi-tubes par projet</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("CALCULER TUBES", use_container_width=True, type="primary"):
        add_new_tube()

def display_fond_card():
    """Affiche la carte des fonds"""
    st.markdown("""
    <div class="component-card component-available">
        <h3 style="color: #2c3e50; margin-bottom: 1rem;">FONDS DE RÉCIPIENTS</h3>
        <p><strong>Disponible</strong> - ASME UG-32, UG-27, UG-34</p>
        <p>Dimensionnement complet des différents types de fonds</p>
        <ul style="margin: 0.5rem 0;">
            <li>Elliptiques, torisphériques, hémisphériques</li>
            <li>Fonds plats circulaires et non-circulaires</li>
            <li>Détection automatique du type</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("CALCULER FONDS", use_container_width=True, type="primary", key="main_fond_button"):
        # Debug avant action
        st.write(" Bouton cliqué - avant add_new_fond()")
        
        # Vérification de sécurité
        if 'fond_counter' not in st.session_state:
            st.session_state.fond_counter = 0
        if 'project_fonds' not in st.session_state:
            st.session_state.project_fonds = []
        
        add_new_fond()

def display_plaque_card():
    """Affiche la carte des plaques tubulaires"""
    st.markdown("""
    <div class="component-card component-available">
        <h3 style="color: #2c3e50; margin-bottom: 1rem;">PLAQUES TUBULAIRES</h3>
        <p><strong>Disponible</strong> - ASME Section VIII Division 1</p>
        <p>Calcul des plaques tubulaires selon les normes ASME</p>
        <ul style="margin: 0.5rem 0;">
            <li>Plaque tubulaire fixe</li>
            <li>Plaque tubulaire u-tube</li>
            <li>Multi-plaques par projet</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("CALCULER PLAQUES", use_container_width=True, type="primary"):
        add_new_plaque()  # Va directement vers le calcul
    
def display_project_management():
    """Affiche la section de gestion de projet"""
    st.markdown("### Gestion de Projet")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("Résumé Complet", use_container_width=True, 
                    help="Vue d'ensemble de tous les composants", key="summary_btn"):
            st.session_state.app_state = 'project_summary'
            st.rerun()
    
    with col2:
        project_plaques = st.session_state.get('project_plaques', [])
        total_count = (len(st.session_state.get('project_viroles', [])) + 
                      len(st.session_state.get('project_tubes', [])) + 
                      len(st.session_state.get('project_fonds', []))+
                      len(project_plaques))
        
        if st.button("Générer Rapport", use_container_width=True, 
                    help="Créer un rapport détaillé", key="report_btn"):
            if total_count > 0:
                st.session_state.app_state = 'calculation_report'
                st.rerun()
            else:
                st.warning("Aucun composant calculé à inclure dans le rapport")
    
    with col3:
        if st.button("Nouveau Projet", use_container_width=True, 
                    help="Réinitialiser et commencer un nouveau projet", key="new_project_btn"):
            project_plaques = st.session_state.get('project_plaques', [])
            st.write(f"DEBUG - project_plaques: {len(project_plaques)}")
            total_count = (len(st.session_state.get('project_viroles', [])) + 
              len(st.session_state.get('project_tubes', [])) + 
              len(st.session_state.get('project_fonds', [])) +
              len(project_plaques))  
            
            if total_count > 0:
                st.session_state.show_reset_confirmation = True
                st.rerun()
            else:
                reset_project_completely()
                st.success("Nouveau projet créé")
                st.rerun()

# ================================
# INTERFACES DE CONFIGURATION
# ================================

def virole_configuration():
    """Interface de configuration d'une nouvelle virole"""
    st.markdown("""
    <div class="step-header">
        <h2>Configuration de la Virole</h2>
        <p>Définition des paramètres de base de la virole</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    counter = st.session_state.get('virole_counter', 0)
    
    with col1:
        virole_name = st.text_input(
            "Nom de la virole",
            placeholder="Ex: Virole Corps Principal, Virole Calandre, etc.",
            key=f"virole_name_input_{counter}",
            value=st.session_state.get('stored_virole_name', '')
        )
    
    with col2:
        virole_type = st.selectbox(
            "Type de virole",
            ["Virole Cylindrique", "Virole Conique"],
            key=f"virole_type_input_{counter}",
            index=0 if st.session_state.get('stored_virole_type', 'Virole Cylindrique') == 'Virole Cylindrique' else 1
        )
    
    if virole_name:
        col_btn1, col_btn2 = st.columns(2)
        
        with col_btn1:
            if st.button("Retour", use_container_width=True):
                st.session_state.app_state = 'intro'
                st.rerun()
        
        with col_btn2:
            if st.button("Commencer le calcul", use_container_width=True, type="primary"):
                st.session_state.stored_virole_name = virole_name
                st.session_state.stored_virole_type = virole_type
                st.session_state.app_state = 'virole_calculation'
                st.rerun()
    else:
        st.warning("Veuillez saisir le nom de la virole")

def tube_configuration():
    """Interface de configuration d'un nouveau tube"""
    st.markdown("""
    <div class="step-header">
        <h2>Configuration du Tube</h2>
        <p>Définition des paramètres de base du tube</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    counter = st.session_state.get('tube_counter', 0)
    
    with col1:
        tube_name = st.text_input(
            "Nom du tube",
            placeholder="Ex: Tube Faisceau Principal, Tube Calandre, etc.",
            key=f"tube_name_input_{counter}",
            value=st.session_state.get('stored_tube_name', '')
        )
    
    with col2:
        tube_count = st.number_input(
            "Nombre de tubes identiques",
            value=st.session_state.get('stored_tube_count', 1),
            min_value=1,
            max_value=10000,
            step=1,
            key=f"tube_count_input_{counter}",
            help="Nombre total de tubes ayant les mêmes caractéristiques"
        )
    
    if tube_name:
        col_btn1, col_btn2 = st.columns(2)
        
        with col_btn1:
            if st.button("Retour", use_container_width=True):
                st.session_state.app_state = 'intro'
                st.rerun()
        
        with col_btn2:
            if st.button("Commencer le calcul", use_container_width=True, type="primary"):
                st.session_state.stored_tube_name = tube_name
                st.session_state.stored_tube_count = tube_count
                st.session_state.app_state = 'tube_calculation'
                st.rerun()
    else:
        st.warning("Veuillez saisir le nom du tube")

def fond_configuration():
    """Interface de configuration d'un nouveau fond"""
    
    force_initialize_session_state()
    
    st.markdown("""
    <div class="step-header">
        <h2>Configuration du Fond</h2>
        <p>Définition des paramètres de base du fond</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Détection automatique
    st.markdown("### Analyse Automatique du Type de Fond")
    st.markdown("**Entrez d'abord les dimensions pour une détection automatique :**")
    
    col_detect1, col_detect2 = st.columns(2)
    
    with col_detect1:
        Di_detect = st.number_input(
            "Diamètre intérieur (Di) [mm]",
            min_value=1.0,
            value=1000.0,
            key="detect_Di"
        )
        
        h_detect = st.number_input(
            "Profondeur intérieure (h) [mm]",
            min_value=1.0,
            value=250.0,
            key="detect_h"
        )
    
    with col_detect2:
        De_detect = st.number_input(
            "Diamètre extérieur (De) [mm]",
            min_value=1.0,
            value=1020.0,
            key="detect_De"
        )
        
        r_raccordement_detect = st.number_input(
            "Rayon de raccordement [mm]",
            min_value=1.0,
            value=60.0,
            key="detect_r_raccordement"
        )
        
        R_calotte_detect = st.number_input(
            "Rayon intérieur de calotte [mm]",
            min_value=1.0,
            value=1000.0,
            key="detect_R_calotte"
        )
    
    # Détection automatique simple
    detected_type = "Fond plat"
    
    if abs(h_detect - Di_detect / 4) < 1:
        detected_type = "Fond elliptique"
    
    if detected_type != "Fond plat":
        st.success(f"**Type détecté automatiquement: {detected_type}**")
    else:
        st.info("**Type détecté: Fond plat ou géométrie personnalisée**")
    
    st.markdown("---")
    
    # Configuration du fond
    col1, col2 = st.columns(2)
    
    counter = st.session_state.get('fond_counter', 0)
    
    with col1:
        fond_name = st.text_input(
            "Nom du fond",
            placeholder="Ex: Fond Supérieur, Fond Inférieur, etc.",
            key=f"fond_name_input_{counter}",
            value=st.session_state.get('stored_fond_name', '')
        )
    
    with col2:
        type_options = ["Fond elliptique", "Fond torisphérique", "Fond hémisphérique", "Fond plat"]
        default_index = 0
        if detected_type in type_options:
            default_index = type_options.index(detected_type)
        
        fond_type = st.selectbox(
            "Type de fond",
            type_options,
            key=f"fond_type_input_{counter}",
            index=default_index,
            help=f"Type détecté automatiquement: {detected_type}"
        )
    
    # Informations sur le type
    fond_info = {
        "Fond elliptique": "ASME UG-32 - Calcul face concave/convexe",
        "Fond torisphérique": "ASME UG-32 - Calcul standard industriel",
        "Fond hémisphérique": "ASME UG-27 - Résistance maximale",
        "Fond plat": "ASME UG-34 - Circulaire et non-circulaire"
    }
    
    st.info(f"**Type sélectionné :** {fond_info.get(fond_type, 'Type non reconnu')}")
    
    # Boutons avec vérification
    if fond_name:
        col_btn1, col_btn2 = st.columns(2)
        
        with col_btn1:
            if st.button("Retour", use_container_width=True):
                st.session_state.app_state = 'intro'
                st.rerun()
        
        with col_btn2:
            if st.button("Commencer le calcul", use_container_width=True, type="primary"):
                # Sauvegarder les données
                st.session_state.stored_fond_name = fond_name
                st.session_state.stored_fond_type = fond_type
                st.session_state.stored_fond_dimensions = {
                    'Di': Di_detect,
                    'h': h_detect,
                    'De': De_detect,
                    'r_raccordement': r_raccordement_detect,
                    'R_calotte': R_calotte_detect
                }
                st.session_state.app_state = 'fond_calculation'
                st.rerun()
    else:
        st.warning("Veuillez saisir le nom du fond")

# ================================
# FONCTIONS DE CALCUL VIROLES
# ================================

def virole_internal_pressure_calculation():
    """Calcul de virole cylindrique sous pression interne selon ASME Section VIII Div.1"""
    
    st.markdown("""
    <div class="calculation-section">
        <h3>Calcul sous Pression Interne - ASME UG-27(c)</h3>
        <p>Contraintes circonférentielle et longitudinale</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Paramètres d'entrée
    col1, col2 = st.columns(2)
    
    with col1:
        P = st.number_input("Pression interne (MPa)", value=1.2, min_value=0.0, max_value=30000.0, key="int_P")
        R = st.number_input("Rayon intérieur (mm)", value=1430.0, min_value=0.0, max_value=300000.0, key="int_R")
        S = st.number_input("Contrainte admissible (MPa)", value=115.0, min_value=0.0, max_value=50000.0, key="int_S")
    
    with col2:
        E_long = st.number_input("Efficacité joints longitudinaux", value=0.85, min_value=0.7, max_value=1.0, key="int_E_long")
        E_circ = st.number_input("Efficacité joints circonférentiels", value=0.85, min_value=0.7, max_value=1.0, key="int_E_circ")
        
        check_existing = st.checkbox("Vérifier épaisseur existante", key="int_check_existing")
        if check_existing:
            t_existing = st.number_input("Épaisseur existante (mm)", value=10.0, min_value=0.0, max_value=200.0, key="int_t_existing")
    
    # Bouton de calcul
    if st.button("CALCULER PRESSION INTERNE", use_container_width=True, type="primary", key="calc_internal"):
        # Vérifications préliminaires
        errors = []
        
        if S * E_long - 0.6 * P <= 0:
            errors.append("Contrainte circonférentielle : Dénominateur ≤ 0")
        
        if 2 * S * E_circ + 0.4 * P <= 0:
            errors.append("Contrainte longitudinale : Dénominateur ≤ 0")
        
        if errors:
            for error in errors:
                st.error(error)
        else:
            # Calculs principaux
            t_circ = (P * R) / (S * E_long - 0.6 * P)
            t_long = (P * R) / (2 * S * E_circ + 0.4 * P)
            t_min_required = max(t_circ, t_long)
            
            # Affichage des résultats
            st.markdown("### Résultats")
            
            col_res1, col_res2, col_res3 = st.columns(3)
            
            with col_res1:
                st.metric("Épaisseur circonférentielle", f"{t_circ:.2f} mm")
            
            with col_res2:
                st.metric("Épaisseur longitudinale", f"{t_long:.2f} mm")
            
            with col_res3:
                st.metric("Épaisseur minimale requise", f"{t_min_required:.2f} mm")
            
            # Contrainte gouvernante
            if t_circ > t_long:
                st.info("Contrainte gouvernante : Circonférentielle")
            else:
                st.info("Contrainte gouvernante : Longitudinale")
            
            # Vérification épaisseur existante
            if check_existing:
                if t_existing >= t_min_required:
                    st.success(f"Épaisseur suffisante : {t_existing} mm ≥ {t_min_required:.2f} mm")
                else:
                    st.error(f"Épaisseur insuffisante : {t_existing} mm < {t_min_required:.2f} mm")
            
            # Détails du calcul
            with st.expander("Détails des calculs", expanded=False):
                st.markdown(f"""
                **Formules ASME UG-27(c) :**
                
                **Contrainte circonférentielle :**
                t_circ = (P × R) / (S × E - 0.6 × P)
                t_circ = ({P} × {R}) / ({S} × {E_long} - 0.6 × {P})
                t_circ = {t_circ:.3f} mm
                
                **Contrainte longitudinale :**
                t_long = (P × R) / (2 × S × E + 0.4 × P)
                t_long = ({P} × {R}) / (2 × {S} × {E_circ} + 0.4 × {P})
                t_long = {t_long:.3f} mm
                
                **Épaisseur requise :** max(t_circ, t_long) = {t_min_required:.3f} mm
                """)
            
            # Stockage des résultats
            st.session_state['virole_results'] = {
                'P': P,
                'R': R,
                'S': S,
                'E_long': E_long,
                'E_circ': E_circ,
                't_circ': t_circ,
                't_long': t_long,
                't_min_required': t_min_required,
                'governing_stress': 'Circonférentielle' if t_circ > t_long else 'Longitudinale'
            }

def virole_external_pressure_stepwise():
    """Calcul de virole cylindrique sous pression externe selon ASME UG-28"""
    
    st.markdown("""
    <div class="calculation-section">
        <h3>Calcul sous Pression Externe - ASME UG-28</h3>
        <p>Détermination des facteurs A et B depuis les abaques + Calcul pression admissible</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Initialisation des états
    if 'external_step' not in st.session_state:
        st.session_state.external_step = 0
    if 'external_results' not in st.session_state:
        st.session_state.external_results = {}
    
    # Vérifier si on a des résultats de pression interne
    t_from_internal = None
    R_from_internal = None
    if 'virole_results' in st.session_state:
        internal_results = st.session_state['virole_results']
        if 't_min_required' in internal_results:
            t_from_internal = internal_results['t_min_required']
            R_from_internal = internal_results.get('R', 1430.0)
    
    # Notification si épaisseur disponible
    if t_from_internal:
        st.info(f"Épaisseur calculée pour pression interne : {t_from_internal:.2f} mm (Rayon : {R_from_internal:.1f} mm)")
    
    # Définition des étapes
    steps = [
        "Paramètres d'entrée",
        "Calculs géométriques", 
        "Facteur A (Abaques)",
        "Facteur B (Abaques)",
        "Pression admissible",
        "Vérification"
    ]
    
    # Indicateur de progression
    st.markdown("**Progression :**")
    progress_html = '<div class="progress-bar">'
    for i, step in enumerate(steps):
        if i <= st.session_state.external_step:
            progress_html += f'<span class="progress-step progress-active">{i+1}. {step}</span>'
        else:
            progress_html += f'<span class="progress-step progress-inactive">{i+1}. {step}</span>'
    progress_html += '</div>'
    st.markdown(progress_html, unsafe_allow_html=True)
    
    st.markdown(f"**Étape {st.session_state.external_step + 1}/{len(steps)} :** {steps[st.session_state.external_step]}")
    
    # ÉTAPE 1: Paramètres d'entrée
    if st.session_state.external_step == 0:
        st.markdown("### Étape 1: Paramètres d'entrée")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Paramètres de charge**")
            
            P_ext = st.number_input(
                "Pression externe de calcul P (MPa)",
                value=st.session_state.external_results.get('P_ext', 0.1),
                min_value=0.000,
                max_value=2000.0,
                format="%.3f",
                key="ext_P_ext"
            )
            
            R = st.number_input(
                "Rayon intérieur R (mm)",
                value=st.session_state.external_results.get('R', R_from_internal if R_from_internal else 1430.0),
                min_value=0.0,
                max_value=500000.0,
                key="ext_R"
            )
            
            L = st.number_input(
                "Longueur non supportée L (mm)",
                value=st.session_state.external_results.get('L', 6000.0),
                min_value=0.0,
                max_value=100000.0,
                key="ext_L"
            )
        
        with col2:
            st.markdown("**Matériau et épaisseur**")
            
            # Choix d'épaisseur
            use_internal = st.checkbox(
                "Utiliser épaisseur du calcul interne",
                value=t_from_internal is not None,
                disabled=t_from_internal is None,
                key="ext_use_internal"
            )
            
            if use_internal and t_from_internal:
                t = t_from_internal
                st.write(f"Épaisseur utilisée : {t:.2f} mm")
            else:
                t = st.number_input(
                    "Épaisseur de paroi t (mm)",
                    value=st.session_state.external_results.get('t', 10.0),
                    min_value=0.0,
                    max_value=200000.0,
                    key="ext_t"
                )
        
        # Bouton pour passer à l'étape suivante
        if st.button("Étape suivante", use_container_width=True, type="primary", key="ext_step_1"):
            st.session_state.external_results.update({
                'P_ext': P_ext,
                'R': R,
                'L': L,
                't': t
            })
            st.session_state.external_step = 1
            st.rerun()
    
    # ÉTAPE 2: Calculs géométriques
    elif st.session_state.external_step == 1:
        st.markdown("### Étape 2: Calculs géométriques")
        
        results = st.session_state.external_results
        
        # Calculs
        Do = 2 * (results['R'] + results['t'])
        Do_over_t = Do / results['t']
        L_over_Do = results['L'] / Do
        
        # Affichage des résultats
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Paramètres utilisés**")
            st.write(f"Rayon intérieur : {results['R']} mm")
            st.write(f"Épaisseur : {results['t']} mm")
            st.write(f"Longueur : {results['L']} mm")
            
            st.markdown("**Calcul du diamètre extérieur :**")
            st.write(f"Do = 2 × (R + t) = 2 × ({results['R']} + {results['t']}) = {Do:.1f} mm")
        
        with col2:
            st.markdown("**Rapports calculés**")
            
            st.metric("Rapport Do/t", f"{Do_over_t:.2f}")
            st.metric("Rapport L/Do", f"{L_over_Do:.4f}")
            st.metric("Diamètre extérieur Do", f"{Do:.1f} mm")
        
        # Sauvegarder les résultats
        st.session_state.external_results.update({
            'Do': Do,
            'Do_over_t': Do_over_t,
            'L_over_Do': L_over_Do
        })
        
        # Boutons de navigation
        col_btn1, col_btn2 = st.columns(2)
        with col_btn1:
            if st.button("Étape précédente", use_container_width=True, key="ext_prev_2"):
                st.session_state.external_step = 0
                st.rerun()
        with col_btn2:
            if st.button("Étape suivante", use_container_width=True, type="primary", key="ext_next_2"):
                st.session_state.external_step = 2
                st.rerun()
    
    # ÉTAPE 3: Détermination du facteur A
    elif st.session_state.external_step == 2:
        st.markdown("### Étape 3: Détermination du facteur A")
        
        results = st.session_state.external_results
        Do_over_t = results['Do_over_t']
        L_over_Do_original = results['L_over_Do']
        
        # Application des limites ASME selon UG-28
        L_over_Do_clamped = max(0.05, min(50.0, L_over_Do_original))
        
        # Détermination de la page d'abaque
        if L_over_Do_clamped <= 1.2:
            page_abaque = 749
        else:
            page_abaque = 748
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Procédure ASME pour déterminer le facteur A :**")
            st.markdown("""
            1. **Utiliser l'abaque géométrique Fig. G** dans ASME Section II, Part D, Subpart 3
            2. **Entrer avec L/Do** (limité entre 0.05 et 50)
            3. **Se déplacer horizontalement** jusqu'à la ligne Do/t
            4. **Se déplacer verticalement vers le bas** pour lire A
            """)
            
            st.markdown(f"""
            **Valeurs pour l'abaque :**
            - L/Do original = {L_over_Do_original:.4f}
            - L/Do utilisé = {L_over_Do_clamped:.4f} (limité selon ASME)
            - Do/t = {Do_over_t:.2f}
            """)
            
            # Détermination de la page
            if L_over_Do_original < 0.05:
                st.warning(f"L/Do = {L_over_Do_original:.4f} < 0.05 → Valeur limitée à 0.05")
            elif L_over_Do_original > 50:
                st.warning(f"L/Do = {L_over_Do_original:.4f} > 50 → Valeur limitée à 50")
            
            st.info(f"**Utiliser page {page_abaque}** de l'abaque ASME")
        
        with col2:
            A_factor = st.number_input(
                "Facteur A (lu depuis l'abaque Fig. G)",
                value=st.session_state.external_results.get('A_factor', 0.00034),
                min_value=0.0000001,
                max_value=1.0,
                step=0.0001,
                format="%.6f",
                key="ext_A_factor"
            )
        
        # Sauvegarder les résultats
        st.session_state.external_results.update({
            'A_factor': A_factor,
            'L_over_Do_clamped': L_over_Do_clamped,
            'page_abaque': page_abaque
        })
        
        # Boutons de navigation
        col_btn1, col_btn2 = st.columns(2)
        with col_btn1:
            if st.button("Étape précédente", use_container_width=True, key="ext_prev_3"):
                st.session_state.external_step = 1
                st.rerun()
        with col_btn2:
            if st.button("Étape suivante", use_container_width=True, type="primary", key="ext_next_3"):
                st.session_state.external_step = 3
                st.rerun()
    
    # ÉTAPE 4: Détermination du facteur B
    elif st.session_state.external_step == 3:
        st.markdown("### Étape 4: Détermination du facteur B")
        
        results = st.session_state.external_results
        A_factor = results['A_factor']
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Procédure ASME pour déterminer le facteur B :**")
            st.markdown("""
            1. **Entrer dans l'abaque matériau a partir de la page 750 ASME II** avec la valeur A et la température de calcul
            2. **Si A est à droite** de la fin de ligne du matériau → utiliser la valeur B maximale
            3. **Si A est à gauche** de la ligne matériau → voir étape 7 (utiliser formule avec A)
            """)
            
            material_ref = st.text_input(
                "Référence matériau",
                value=st.session_state.external_results.get('material_ref', 'SA-516 Gr 70'),
                help="Ex: SA-516 Gr 70, SA-240 Type 304, etc.",
                key="ext_material_ref"
            )
            
            temperature = st.number_input(
                "Température de calcul (°C)",
                value=st.session_state.external_results.get('temperature', 300.0),
                min_value=-500.0,
                max_value=1000.0,
                key="ext_temperature"
            )
            
            st.write(f"**Valeur A à utiliser :** {A_factor:.6f}")
        
        with col2:
            # Choix de la méthode selon la position de A sur l'abaque matériau
            method = st.radio(
                "Position de A sur l'abaque matériau",
                [
                    "A est sur la courbe matériau → lire B",
                    "A est à gauche de la courbe → utiliser formule Pa avec A"
                ],
                help="Vérifiez la position de A sur l'abaque matériau",
                key="ext_method_choice"
            )
            
            if method.startswith("A est sur la courbe"):
                B_factor = st.number_input(
                    "Facteur B (lu depuis l'abaque matériau)",
                    value=st.session_state.external_results.get('B_factor', 31.77),
                    min_value=0.0,
                    max_value=50000.0,
                    key="ext_B_factor"
                )
                use_A_formula = False
                
            else:
                st.info("A est à gauche de la courbe → on utilisera directement la formule Pa = (2×A×E)/(3×Do/t)")
                st.warning("**Module d'élasticité E requis** pour ce calcul")
                
                E_modulus = st.number_input(
                    "Module d'élasticité E (MPa)",
                    value=st.session_state.external_results.get('E_modulus', 200000.0),
                    min_value=100000.0,
                    max_value=300000.0,
                    step=1000.0,
                    key="ext_E_modulus_late"
                )
                
                B_factor = None
                use_A_formula = True
        
        # Sauvegarder les paramètres
        update_data = {
            'material_ref': material_ref,
            'temperature': temperature,
            'B_factor': B_factor,
            'use_A_formula': use_A_formula
        }
        
        # Sauvegarder E seulement si nécessaire
        if use_A_formula:
            update_data['E_modulus'] = E_modulus
            
        st.session_state.external_results.update(update_data)
        
        # Boutons de navigation
        col_btn1, col_btn2 = st.columns(2)
        with col_btn1:
            if st.button("Étape précédente", use_container_width=True, key="ext_prev_4"):
                st.session_state.external_step = 2
                st.rerun()
        with col_btn2:
            if st.button("Étape suivante", use_container_width=True, type="primary", key="ext_next_4"):
                st.session_state.external_step = 4
                st.rerun()
    
    # ÉTAPE 5: Calcul de la pression admissible
    elif st.session_state.external_step == 4:
        st.markdown("### Étape 5: Calcul de la pression admissible")
        
        results = st.session_state.external_results
        Do_over_t = results['Do_over_t']
        A_factor = results['A_factor']
        use_A_formula = results['use_A_formula']
        
        if use_A_formula:
            # Cas où A est à gauche de la courbe matériau - Étape 7 ASME
            E_modulus = results['E_modulus']
            Pa_final = (2 * A_factor * E_modulus) / (3 * Do_over_t)
            
            st.markdown("**Formule utilisée (A à gauche de la courbe matériau) :**")
            st.code(f"""
Étape 7 ASME : Pa = (2 × A × E) / (3 × Do/t)
Pa = (2 × {A_factor:.6f} × {E_modulus}) / (3 × {Do_over_t:.2f})
Pa = {Pa_final:.6f} MPa
            """)
            
            method_used = "Formule avec facteur A (Étape 7)"
            
        else:
            # Cas normal avec facteur B disponible
            B_factor = results['B_factor']
            Pa_final = (4 * B_factor) / (3 * Do_over_t)
            
            st.markdown("**Formule utilisée (facteur B disponible) :**")
            st.code(f"""
Pa = 4 × B / 3 × (Do/t)
Pa = (4 × {B_factor}) / (3 × {Do_over_t:.2f})
Pa = {Pa_final:.6f} MPa
            """)
            
            method_used = "Formule avec facteur B"
        
        st.success(f"**Pression admissible Pa = {Pa_final:.6f} MPa**")
        st.info(f"**Méthode utilisée :** {method_used}")
        
        # Sauvegarder les résultats
        st.session_state.external_results.update({
            'Pa_final': Pa_final,
            'method_used': method_used
        })
        
        # Boutons de navigation
        col_btn1, col_btn2 = st.columns(2)
        with col_btn1:
            if st.button("Étape précédente", use_container_width=True, key="ext_prev_5"):
                st.session_state.external_step = 3
                st.rerun()
        with col_btn2:
            if st.button("Étape suivante", use_container_width=True, type="primary", key="ext_next_5"):
                st.session_state.external_step = 5
                st.rerun()
    
    # ÉTAPE 6: Vérification finale
    elif st.session_state.external_step == 5:
        st.markdown("### Étape 6: Vérification finale")
        
        results = st.session_state.external_results
        P_ext = results['P_ext']
        Pa_final = results['Pa_final']
        
        # Vérifications
        pressure_ok = Pa_final >= P_ext
        utilization = (P_ext / Pa_final) * 100 if Pa_final > 0 else float('inf')
        
        # Affichage des résultats
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Comparaison des pressions**")
            
            st.metric("Pression appliquée", f"{P_ext:.4f} MPa")
            st.metric("Pression admissible", f"{Pa_final:.4f} MPa")
            
        with col2:
            if pressure_ok:
                st.success(f"**CONFORME** - La virole résiste à la pression externe")
                st.write(f"Taux d'utilisation : {utilization:.1f}%")
                
                if utilization > 90:
                    st.warning("Taux d'utilisation élevé (>90%)")
                elif utilization < 50:
                    st.info("Design conservateur")
            else:
                st.error(f"**NON CONFORME** - La virole ne résiste pas")
                st.write(f"Dépassement : {utilization - 100:.1f}%")
                
                # Recommandations simplifiées
                t_current = results['t']
                t_required = t_current * math.sqrt(P_ext / Pa_final)
                
                st.markdown("**Recommandations :**")
                st.write(f"• Augmenter l'épaisseur à environ {t_required:.2f} mm")
                st.write(f"• Ou réduire la longueur non supportée")
                st.write(f"• Ou ajouter des raidisseurs")

        # Résumé complet
        with st.expander("Détails complets du calcul", expanded=False):
            st.markdown(f"""
            **PARAMÈTRES :**
            - Pression externe : {results['P_ext']:.4f} MPa
            - Rayon intérieur : {results['R']:.1f} mm
            - Longueur : {results['L']:.1f} mm
            - Épaisseur : {results['t']:.2f} mm
            - Matériau : {results.get('material_ref', 'N/A')}
            - Température : {results.get('temperature', 'N/A')}°C
            
            **CALCULS GÉOMÉTRIQUES :**
            - Do : {results['Do']:.1f} mm
            - Do/t : {results['Do_over_t']:.2f}
            - L/Do : {results['L_over_Do']:.4f}
            - L/Do utilisé : {results['L_over_Do_clamped']:.4f}
            
            **FACTEURS ASME :**
            - Facteur A : {results['A_factor']:.6f}
            - Facteur B : {results.get('B_factor', 'N/A')}
            - Méthode : {results['method_used']}
            
            **RÉSULTAT FINAL :**
            - Pression admissible : {Pa_final:.6f} MPa
            - Status : {'CONFORME' if pressure_ok else 'NON CONFORME'}
            """)
        
        # Sauvegarder les résultats finaux
        st.session_state.external_results.update({
            'pressure_ok': pressure_ok,
            'utilization': utilization,
            'final_verification_complete': True
        })
        
        # Boutons de navigation
        col_btn1, col_btn2 = st.columns(2)
        with col_btn1:
            if st.button("Étape précédente", use_container_width=True, key="ext_prev_6"):
                st.session_state.external_step = 4
                st.rerun()
        with col_btn2:
            if st.button("Calcul terminé", use_container_width=True, type="primary", key="ext_finish"):
                st.success("Calcul de pression externe terminé avec succès !")

def virole_conique_internal_pressure():
    """Calcul de virole conique sous pression interne selon ASME UG-32(e)"""
    
    st.markdown("### Calcul sous Pression Interne")
    st.markdown("**Référence : ASME UG-32(e) - Viroles coniques (α ≤ 30°)**")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Paramètres géométriques**")
        P = st.number_input("Pression interne (MPa)", value=1.0, min_value=0.01, max_value=3000.0, key="con_int_P")
        DLi = st.number_input("Diamètre intérieur grand bout DLi (mm)", value=600.0, min_value=20.0, max_value=30000.0, key="con_int_DLi")
        Dsi = st.number_input("Diamètre intérieur petit bout Dsi (mm)", value=400.0, min_value=20.0, max_value=30000.0, key="con_int_Dsi")
        L = st.number_input("Longueur axiale L (mm)", value=1000.0, min_value=100.0, max_value=10000.0, key="con_int_L")
        
        # Validation géométrique
        if Dsi >= DLi:
            st.error("Le diamètre grand bout (DLi) doit être supérieur au petit bout (Dsi)")
            return
    
    with col2:
        st.markdown("**Paramètres matériau**")
        S = st.number_input("Contrainte admissible (MPa)", value=138.0, min_value=50.0, max_value=5000.0, key="con_int_S")
        E = st.number_input("Efficacité des joints", value=1.0, min_value=0.6, max_value=1.0, key="con_int_E")
        
        # Option pour vérifier épaisseur existante
        check_existing = st.checkbox("Vérifier épaisseur existante", key="con_int_check")
        if check_existing:
            t_existing = st.number_input("Épaisseur existante (mm)", value=10.0, min_value=0.0, max_value=200.0, key="con_int_t_existing")
    
    # Bouton de calcul
    if st.button("CALCULER VIROLE CONIQUE INTERNE", use_container_width=True, type="primary", key="calc_conique_internal"):
        
        # Calcul automatique de l'angle alpha
        alpha = math.degrees(math.atan((DLi - Dsi) / (2 * L)))
        
        # Validation de l'angle
        if alpha > 30:
            st.error(f"Demi-angle calculé α = {alpha:.2f}° > 30° : Cette formule ne s'applique pas. Utilisez des procédures spéciales.")
            return
        
        # Calculs selon la formule ASME
        alpha_rad = math.radians(alpha)
        cos_alpha = math.cos(alpha_rad)
        
        # Vérifications préliminaires
        if S * E - 0.6 * P <= 0:
            st.error("Erreur : Dénominateur ≤ 0. Vérifiez les valeurs de contrainte et pression.")
            return
        
        # Formule ASME UG-32(e) : t = P*DLi / (2*cos(α)*(SE - 0.6P))
        t_required = (P * DLi) / (2 * cos_alpha * (S * E - 0.6 * P))
        
        # Affichage des résultats
        st.markdown("### Résultats")
        
        col_res1, col_res2, col_res3 = st.columns(3)
        
        with col_res1:
            st.metric("Demi-angle α calculé", f"{alpha:.2f}°")
            st.metric("Diamètre utilisé (DLi)", f"{DLi:.1f} mm")
        
        with col_res2:
            st.metric("Facteur cos(α)", f"{cos_alpha:.4f}")
            st.metric("Longueur axiale", f"{L:.1f} mm")
        
        with col_res3:
            st.metric("Épaisseur requise", f"{t_required:.2f} mm")
        
        # Vérification épaisseur existante
        if check_existing:
            if t_existing >= t_required:
                st.success(f"Épaisseur suffisante : {t_existing} mm ≥ {t_required:.2f} mm")
            else:
                st.error(f"Épaisseur insuffisante : {t_existing} mm < {t_required:.2f} mm")
        
        # Détails du calcul
        with st.expander("Détails des calculs", expanded=False):
            st.markdown(f"""
            **Calcul automatique de l'angle :**
            
            α = arctan((DLi - Dsi) / (2 × L))
            α = arctan(({DLi} - {Dsi}) / (2 × {L})) = {alpha:.3f}°
            
            **Formule ASME UG-32(e) :**
            
            t = P × DLi / (2 × cos(α) × (S × E - 0.6 × P))
            
            **Où :**
            - P = {P} MPa (pression interne)
            - DLi = {DLi} mm (diamètre intérieur grand bout - gouvernant)
            - S = {S} MPa (contrainte admissible)
            - E = {E} (efficacité des joints)
            - α = {alpha:.3f}° (demi-angle au sommet calculé)
            - cos(α) = {cos_alpha:.4f}
            
            **Calcul :**
            
            t = {P} × {DLi} / (2 × {cos_alpha:.4f} × ({S} × {E} - 0.6 × {P}))
            
            t = {t_required:.3f} mm
            
            **Note :** Cette formule s'applique uniquement pour α ≤ 30°
            """)
        
        # Stockage des résultats
        st.session_state['conique_results'] = {
            'type': 'conique_interne',
            'P': P,
            'DLi': DLi,
            'Dsi': Dsi,
            'L': L,
            'alpha': alpha,
            'S': S,
            'E': E,
            'cos_alpha': cos_alpha,
            't_required': t_required
        }

def virole_conique_external_pressure():
    """Calcul de virole conique sous pression externe"""
    
    st.markdown("### Calcul sous Pression Externe")
    st.markdown("**Référence : ASME UG-28 adapté aux viroles coniques**")
    
    # Initialisation des états
    if 'conique_ext_step' not in st.session_state:
        st.session_state.conique_ext_step = 0
    if 'conique_ext_results' not in st.session_state:
        st.session_state.conique_ext_results = {}
    
    # Vérifier si on a des résultats de pression interne conique
    t_from_internal = None
    DLi_from_internal = None
    Dsi_from_internal = None
    L_from_internal = None
    alpha_from_internal = None
    
    if 'conique_results' in st.session_state:
        internal_results = st.session_state['conique_results']
        if 't_required' in internal_results:
            t_from_internal = internal_results['t_required']
            DLi_from_internal = internal_results.get('DLi', 600.0)
            Dsi_from_internal = internal_results.get('Dsi', 400.0)
            L_from_internal = internal_results.get('L', 1000.0)
            alpha_from_internal = internal_results.get('alpha', 15.0)
    
    # Définition des étapes
    steps = [
        "Paramètres d'entrée",
        "Calculs géométriques",
        "Facteur A (Abaques)",
        "Facteur B (Abaques)", 
        "Pression admissible",
        "Vérification"
    ]
    
    # Indicateur de progression
    st.markdown("**Progression :**")
    progress_html = '<div class="progress-bar">'
    for i, step in enumerate(steps):
        if i <= st.session_state.conique_ext_step:
            progress_html += f'<span class="progress-step progress-active">{i+1}. {step}</span>'
        else:
            progress_html += f'<span class="progress-step progress-inactive">{i+1}. {step}</span>'
    progress_html += '</div>'
    st.markdown(progress_html, unsafe_allow_html=True)
    
    st.markdown(f"**Étape {st.session_state.conique_ext_step + 1}/{len(steps)} :** {steps[st.session_state.conique_ext_step]}")
    
    # ÉTAPE 1: Paramètres d'entrée
    if st.session_state.conique_ext_step == 0:
        st.markdown("### Étape 1: Paramètres d'entrée")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Paramètres de charge**")
            
            P_ext = st.number_input(
                "Pression externe (MPa)",
                value=st.session_state.conique_ext_results.get('P_ext', 0.1),
                min_value=0.001,
                max_value=10.0,
                step=0.01,
                key="conique_ext_P"
            )
            
            # Récupérer les diamètres du calcul interne
            use_internal_geom = st.checkbox(
                "Utiliser géométrie du calcul interne",
                value=DLi_from_internal is not None,
                disabled=DLi_from_internal is None,
                key="conique_ext_use_internal_geom"
            )
            
            if use_internal_geom and DLi_from_internal:
                DLi = DLi_from_internal
                Dsi = Dsi_from_internal
                L = L_from_internal
                alpha = alpha_from_internal
                st.write(f"DLi utilisé : {DLi:.1f} mm")
                st.write(f"Dsi utilisé : {Dsi:.1f} mm") 
                st.write(f"L utilisé : {L:.1f} mm")
                st.write(f"α utilisé : {alpha:.2f}°")
            else:
                DLi = st.number_input(
                    "Diamètre intérieur grand bout DLi (mm)",
                    value=st.session_state.conique_ext_results.get('DLi', 600.0),
                    min_value=50.0,
                    max_value=30000.0,
                    step=10.0,
                    key="conique_ext_DLi"
                )
                
                Dsi = st.number_input(
                    "Diamètre intérieur petit bout Dsi (mm)",
                    value=st.session_state.conique_ext_results.get('Dsi', 400.0),
                    min_value=20.0,
                    max_value=30000.0,
                    step=10.0,
                    key="conique_ext_Dsi"
                )
                
                L = st.number_input(
                    "Longueur axiale L (mm)",
                    value=st.session_state.conique_ext_results.get('L', 1000.0),
                    min_value=100.0,
                    max_value=10000.0,
                    step=50.0,
                    key="conique_ext_L"
                )
                
                # Calcul automatique de l'angle
                alpha = math.degrees(math.atan((DLi - Dsi) / (2 * L)))
                st.write(f"α calculé : {alpha:.2f}°")
        
        with col2:
            st.markdown("**Épaisseur**")
            
            use_internal = st.checkbox(
                "Utiliser épaisseur du calcul interne",
                value=t_from_internal is not None,
                disabled=t_from_internal is None,
                key="conique_ext_use_internal"
            )
            
            if use_internal and t_from_internal:
                t = t_from_internal
                st.write(f"Épaisseur utilisée : {t:.2f} mm")
            else:
                t = st.number_input(
                    "Épaisseur t (mm)",
                    value=st.session_state.conique_ext_results.get('t', 10.0),
                    min_value=1.0,
                    max_value=200.0,
                    step=0.1,
                    key="conique_ext_t"
                )
        
        # Bouton pour passer à l'étape suivante
        if st.button("Étape suivante", use_container_width=True, type="primary", key="conique_ext_step_1"):
            st.session_state.conique_ext_results.update({
                'P_ext': P_ext,
                'DLi': DLi,
                'Dsi': Dsi,
                'L': L,
                'alpha': alpha,
                't': t
            })
            st.session_state.conique_ext_step = 1
            st.rerun()
    
    # ÉTAPE 2: Calculs géométriques
    elif st.session_state.conique_ext_step == 1:
        st.markdown("### Étape 2: Calculs géométriques")
        
        results = st.session_state.conique_ext_results
        
        # Récupérer les paramètres
        DLi = results['DLi']
        Dsi = results['Dsi']
        L = results['L']
        alpha = results['alpha']
        t = results['t']
        
        # Calculs selon vos formules spécifiées
        # Diamètres extérieurs
        DL = DLi + 2 * t  # Diamètre extérieur côté large
        Ds = Dsi + 2 * t  # Diamètre extérieur côté petit
        
        # Formule spécifiée Le = (L/2) * (1 + Ds/DL)
        Le = (L / 2) * (1 + Ds / DL)
        
        # Formule spécifiée te = t * cos(alpha)
        alpha_rad = math.radians(alpha)
        te = t * math.cos(alpha_rad)
        
        # Rapports pour l'abaque
        Le_over_DL = Le / DL
        DL_over_te = DL / te
        
        # Application des limites ASME
        Le_over_DL_clamped = max(0.05, min(50.0, Le_over_DL))
        
        # Affichage des résultats
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Calculs géométriques :**")
            st.write(f"DLi = {DLi:.1f} mm")
            st.write(f"Dsi = {Dsi:.1f} mm")
            st.write(f"L = {L:.1f} mm")
            st.write(f"α = {alpha:.2f}°")
            st.write(f"t = {t:.2f} mm")
            
            st.markdown("**Calculs des diamètres extérieurs :**")
            st.write(f"DL = DLi + 2×t = {DL:.1f} mm")
            st.write(f"Ds = Dsi + 2×t = {Ds:.1f} mm")
            
            st.markdown("**Formules spécifiées :**")
            st.write(f"Le = (L/2) × (1 + Ds/DL) = {Le:.1f} mm")
            st.write(f"te = t × cos(α) = {te:.3f} mm")
        
        with col2:
            st.markdown("**Rapports pour abaques :**")
            st.metric("Le/DL", f"{Le_over_DL:.4f}")
            st.metric("Le/DL utilisé", f"{Le_over_DL_clamped:.4f}")
            st.metric("DL/te", f"{DL_over_te:.2f}")
            
            if Le_over_DL != Le_over_DL_clamped:
                st.warning("Rapport Le/DL limité selon ASME")
        
        # Sauvegarder les résultats
        st.session_state.conique_ext_results.update({
            'DL': DL,
            'Ds': Ds,
            'Le': Le,
            'te': te,
            'Le_over_DL': Le_over_DL,
            'Le_over_DL_clamped': Le_over_DL_clamped,
            'DL_over_te': DL_over_te
        })
        
        # Boutons de navigation
        col_btn1, col_btn2 = st.columns(2)
        with col_btn1:
            if st.button("Étape précédente", use_container_width=True, key="conique_ext_prev_2"):
                st.session_state.conique_ext_step = 0
                st.rerun()
        with col_btn2:
            if st.button("Étape suivante", use_container_width=True, type="primary", key="conique_ext_next_2"):
                st.session_state.conique_ext_step = 2
                st.rerun()
    
    # ÉTAPE 3: Détermination du facteur A
    elif st.session_state.conique_ext_step == 2:
        st.markdown("### Étape 3: Détermination du facteur A")
        
        results = st.session_state.conique_ext_results
        DL_over_te = results['DL_over_te']
        Le_over_DL_clamped = results['Le_over_DL_clamped']
        
        # Détermination de la page d'abaque
        if Le_over_DL_clamped <= 1.2:
            page_abaque = 749
        else:
            page_abaque = 748
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Procédure ASME pour déterminer le facteur A :**")
            st.markdown("""
            1. **Utiliser l'abaque géométrique Fig. G**
            2. **Entrer avec Le/DL** (limité entre 0.05 et 50)
            3. **Se déplacer horizontalement** jusqu'à la ligne DL/te
            4. **Se déplacer verticalement vers le bas** pour lire A
            """)
            
            st.markdown(f"""
            **Valeurs pour l'abaque :**
            - Le/DL = {Le_over_DL_clamped:.4f} (entrée horizontale)
            - DL/te = {DL_over_te:.2f} (ligne à utiliser)
            - Page d'abaque = {page_abaque}
            """)
        
        with col2:
            A_factor = st.number_input(
                "Facteur A (lu depuis l'abaque Fig. G)",
                value=st.session_state.conique_ext_results.get('A_factor', 0.0001),
                min_value=0.0000001,
                max_value=1.0,
                step=0.0001,
                format="%.6f",
                key="conique_ext_A_factor"
            )
        
        # Sauvegarder le facteur A
        st.session_state.conique_ext_results['A_factor'] = A_factor
        
        # Boutons de navigation
        col_btn1, col_btn2 = st.columns(2)
        with col_btn1:
            if st.button("Étape précédente", use_container_width=True, key="conique_ext_prev_3"):
                st.session_state.conique_ext_step = 1
                st.rerun()
        with col_btn2:
            if st.button("Étape suivante", use_container_width=True, type="primary", key="conique_ext_next_3"):
                st.session_state.conique_ext_step = 3
                st.rerun()
    
    # ÉTAPE 4: Détermination du facteur B
    elif st.session_state.conique_ext_step == 3:
        st.markdown("### Étape 4: Détermination du facteur B")
        
        results = st.session_state.conique_ext_results
        A_factor = results['A_factor']
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Même procédure que pour cylindriques**")
            
            material_ref = st.text_input(
                "Référence matériau",
                value=st.session_state.conique_ext_results.get('material_ref', 'SA-516 Gr 70'),
                key="conique_ext_material"
            )
            
            temperature = st.number_input(
                "Température (°C)",
                value=st.session_state.conique_ext_results.get('temperature', 20.0),
                key="conique_ext_temp"
            )
            
            st.write(f"A = {A_factor:.6f}")
        
        with col2:
            method = st.radio(
                "Position de A sur l'abaque matériau",
                [
                    "A sur la courbe → lire B",
                    "A à gauche → utiliser formule avec A"
                ],
                key="conique_ext_method"
            )
            
            if method.startswith("A sur la courbe"):
                B_factor = st.number_input(
                    "Facteur B (abaque matériau)",
                    value=st.session_state.conique_ext_results.get('B_factor', 10000.0),
                    min_value=0.1,
                    max_value=50000.0,
                    key="conique_ext_B"
                )
                use_A_formula = False
                
            else:
                st.warning("Module E requis pour formule avec A")
                E_modulus = st.number_input(
                    "Module E (MPa)",
                    value=st.session_state.conique_ext_results.get('E_modulus', 200000.0),
                    min_value=100000.0,
                    max_value=300000.0,
                    key="conique_ext_E"
                )
                B_factor = 0.0
                use_A_formula = True
        
        # Sauvegarder
        update_data = {
            'material_ref': material_ref,
            'temperature': temperature,
            'B_factor': B_factor,
            'use_A_formula': use_A_formula
        }
        if use_A_formula:
            update_data['E_modulus'] = E_modulus
        
        st.session_state.conique_ext_results.update(update_data)
        
        # Boutons de navigation
        col_btn1, col_btn2 = st.columns(2)
        with col_btn1:
            if st.button("Étape précédente", use_container_width=True, key="conique_ext_prev_4"):
                st.session_state.conique_ext_step = 2
                st.rerun()
        with col_btn2:
            if st.button("Étape suivante", use_container_width=True, type="primary", key="conique_ext_next_4"):
                st.session_state.conique_ext_step = 4
                st.rerun()
    
    # ÉTAPE 5: Calcul de la pression admissible
    elif st.session_state.conique_ext_step == 4:
        st.markdown("### Étape 5: Calcul de la pression admissible")
        
        results = st.session_state.conique_ext_results
        DL_over_te = results['DL_over_te']
        A_factor = results['A_factor']
        use_A_formula = results['use_A_formula']
        
        # Vérification pour éviter division par zéro
        if DL_over_te <= 0:
            st.error("Erreur : DL/te ≤ 0. Vérifiez les valeurs d'épaisseur.")
            return
        
        if use_A_formula:
            # Formule avec facteur A
            E_modulus = results['E_modulus']
            Pa_final = (2 * A_factor * E_modulus) / (3 * DL_over_te)
            method_used = "Formule avec A (conique)"
            
            st.code(f"""
Pa = (2 × A × E) / (3 × DL/te)
Pa = (2 × {A_factor:.6f} × {E_modulus}) / (3 × {DL_over_te:.2f})
Pa = {Pa_final:.6f} MPa
            """)
        else:
            # Formule avec facteur B
            B_factor = results['B_factor']
            if B_factor <= 0:
                st.error("Erreur : Facteur B ≤ 0. Vérifiez la valeur du facteur B.")
                return
            
            Pa_final = (4 * B_factor) / (3 * DL_over_te)
            method_used = "Formule avec B (conique)"
            
            st.code(f"""
Pa = (4 × B) / (3 × DL/te)
Pa = (4 × {B_factor}) / (3 × {DL_over_te:.2f})
Pa = {Pa_final:.6f} MPa
            """)
        
        st.success(f"**Pression admissible Pa = {Pa_final:.6f} MPa**")
        
        # Sauvegarder
        st.session_state.conique_ext_results.update({
            'Pa_final': Pa_final,
            'method_used': method_used
        })
        
        # Boutons de navigation
        col_btn1, col_btn2 = st.columns(2)
        with col_btn1:
            if st.button("Étape précédente", use_container_width=True, key="conique_ext_prev_5"):
                st.session_state.conique_ext_step = 3
                st.rerun()
        with col_btn2:
            if st.button("Étape suivante", use_container_width=True, type="primary", key="conique_ext_next_5"):
                st.session_state.conique_ext_step = 5
                st.rerun()
    
    # ÉTAPE 6: Vérification finale
    elif st.session_state.conique_ext_step == 5:
        st.markdown("### Étape 6: Vérification finale")
        
        results = st.session_state.conique_ext_results
        P_ext = results['P_ext']
        Pa_final = results['Pa_final']
        
        # Vérifications
        pressure_ok = Pa_final >= P_ext
        utilization = (P_ext / Pa_final) * 100 if Pa_final > 0 else float('inf')
        
        # Affichage des résultats
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Comparaison des pressions**")
            st.metric("Pression appliquée", f"{P_ext:.4f} MPa")
            st.metric("Pression admissible", f"{Pa_final:.4f} MPa")
        
        with col2:
            if pressure_ok:
                st.success(f"**CONFORME** - La virole conique résiste à la pression externe")
                st.write(f"Taux d'utilisation : {utilization:.1f}%")
                
                if utilization > 90:
                    st.warning("Taux d'utilisation élevé (>90%)")
                elif utilization < 50:
                    st.info("Design conservateur")
            else:
                st.error(f"**NON CONFORME** - La virole conique ne résiste pas")
                st.write(f"Dépassement : {utilization - 100:.1f}%")
        
        # Résumé complet
        with st.expander("Résumé complet virole conique", expanded=False):
            st.markdown(f"""
            **VIROLE CONIQUE :**
            - DLi : {results['DLi']:.1f} mm
            - t : {results['t']:.2f} mm
            - Pression externe : {results['P_ext']:.4f} MPa
            
            **TRANSFORMATION ÉQUIVALENTE :**
            - DL : {results['DL']:.1f} mm
            - Le/DL : {results['Le_over_DL_clamped']:.4f}
            - DL/te : {results['DL_over_te']:.2f}
            
            **FACTEURS ASME :**
            - A : {results['A_factor']:.6f}
            - B : {results.get('B_factor', 'N/A')}
            - Méthode : {results['method_used']}
            
            **RÉSULTAT :**
            - Pa : {Pa_final:.6f} MPa
            - Status : {'CONFORME' if pressure_ok else 'NON CONFORME'}
            """)
        
        # Marquer comme terminé
        st.session_state.conique_ext_results.update({
            'pressure_ok': pressure_ok,
            'utilization': utilization,
            'final_verification_complete': True
        })
        
        # Boutons de navigation
        col_btn1, col_btn2 = st.columns(2)
        with col_btn1:
            if st.button("Étape précédente", use_container_width=True, key="conique_ext_prev_6"):
                st.session_state.conique_ext_step = 4
                st.rerun()
        with col_btn2:
            if st.button("Calcul terminé", use_container_width=True, type="primary", key="conique_ext_finish"):
                st.success("Calcul virole conique terminé avec succès !")

# ================================
# FONCTIONS DE CALCUL TUBES
# ================================

def tube_internal_pressure_calculation():
    """Calcul de tube sous pression interne selon ASME Section VIII Div.1 - UG-27"""
    
    st.markdown("""
    <div class="calculation-section">
        <h3>Calcul sous Pression Interne - ASME UG-27(c)</h3>
        <p>Contraintes circonférentielle et longitudinale (identique aux viroles cylindriques)</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Paramètres d'entrée
    col1, col2 = st.columns(2)
    
    with col1:
        P = st.number_input("Pression interne (MPa)", value=1.0, min_value=0.0, max_value=30000.0, key="tube_int_P")
        R = st.number_input("Rayon intérieur (mm)", value=25.0, min_value=0.0, max_value=300000.0, key="tube_int_R")
        S = st.number_input("Contrainte admissible (MPa)", value=138.0, min_value=0.0, max_value=50000.0, key="tube_int_S")
    
    with col2:
        E_long = st.number_input("Efficacité joints longitudinaux", value=1.0, min_value=0.7, max_value=1.0, key="tube_int_E_long")
        E_circ = st.number_input("Efficacité joints circonférentiels", value=1.0, min_value=0.7, max_value=1.0, key="tube_int_E_circ")
        
        check_existing = st.checkbox("Vérifier épaisseur existante", key="tube_int_check_existing")
        if check_existing:
            t_existing = st.number_input("Épaisseur existante (mm)", value=3.0, min_value=0.0, max_value=50.0, key="tube_int_t_existing")
    
    # Bouton de calcul
    if st.button("CALCULER PRESSION INTERNE TUBE", use_container_width=True, type="primary", key="calc_tube_internal"):
        # Vérifications préliminaires
        errors = []
        
        if S * E_long - 0.6 * P <= 0:
            errors.append("Contrainte circonférentielle : Dénominateur ≤ 0")
        
        if 2 * S * E_circ + 0.4 * P <= 0:
            errors.append("Contrainte longitudinale : Dénominateur ≤ 0")
        
        if errors:
            for error in errors:
                st.error(error)
        else:
            # Calculs principaux
            t_circ = (P * R) / (S * E_long - 0.6 * P)
            t_long = (P * R) / (2 * S * E_circ + 0.4 * P)
            t_min_required = max(t_circ, t_long)
            
            # Affichage des résultats
            st.markdown("### Résultats")
            
            col_res1, col_res2, col_res3 = st.columns(3)
            
            with col_res1:
                st.metric("Épaisseur circonférentielle", f"{t_circ:.2f} mm")
            
            with col_res2:
                st.metric("Épaisseur longitudinale", f"{t_long:.2f} mm")
            
            with col_res3:
                st.metric("Épaisseur minimale requise", f"{t_min_required:.2f} mm")
            
            # Contrainte gouvernante
            if t_circ > t_long:
                st.info("Contrainte gouvernante : Circonférentielle")
            else:
                st.info("Contrainte gouvernante : Longitudinale")
            
            # Vérification épaisseur existante
            if check_existing:
                if t_existing >= t_min_required:
                    st.success(f"Épaisseur suffisante : {t_existing} mm ≥ {t_min_required:.2f} mm")
                else:
                    st.error(f"Épaisseur insuffisante : {t_existing} mm < {t_min_required:.2f} mm")
            
            # Note sur le nombre de tubes
            tube_count = st.session_state.get('stored_tube_count', 1)
            st.info(f"**Note :** Ce calcul s'applique à chacun des {tube_count} tubes identiques")
            
            # Détails du calcul
            with st.expander("Détails des calculs", expanded=False):
                st.markdown(f"""
                **Formules ASME UG-27(c) :**
                
                **Contrainte circonférentielle :**
                t_circ = (P × R) / (S × E - 0.6 × P)
                t_circ = ({P} × {R}) / ({S} × {E_long} - 0.6 × {P})
                t_circ = {t_circ:.3f} mm
                
                **Contrainte longitudinale :**
                t_long = (P × R) / (2 × S × E + 0.4 × P)
                t_long = ({P} × {R}) / (2 × {S} × {E_circ} + 0.4 × {P})
                t_long = {t_long:.3f} mm
                
                **Épaisseur requise :** max(t_circ, t_long) = {t_min_required:.3f} mm
                
                **Note :** Calcul identique pour chaque tube ({tube_count} tubes au total)
                """)
            
            # Stockage des résultats
            st.session_state['tube_results'] = {
                'P': P,
                'R': R,
                'S': S,
                'E_long': E_long,
                'E_circ': E_circ,
                't_circ': t_circ,
                't_long': t_long,
                't_min_required': t_min_required,
                'governing_stress': 'Circonférentielle' if t_circ > t_long else 'Longitudinale'
            }

def tube_external_pressure_stepwise():
    """Calcul de tube sous pression externe selon ASME UG-28 (version simplifiée)"""
    
    st.markdown("""
    <div class="calculation-section">
        <h3>Calcul sous Pression Externe - ASME UG-28</h3>
        <p>Détermination des facteurs A et B depuis les abaques + Calcul pression admissible</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Initialisation des états
    if 'tube_external_step' not in st.session_state:
        st.session_state.tube_external_step = 0
    if 'tube_external_results' not in st.session_state:
        st.session_state.tube_external_results = {}
    
    # Vérifier si on a des résultats de pression interne
    t_from_internal = None
    R_from_internal = None
    if 'tube_results' in st.session_state:
        internal_results = st.session_state['tube_results']
        if 't_min_required' in internal_results:
            t_from_internal = internal_results['t_min_required']
            R_from_internal = internal_results.get('R', 25.0)
    
    # Notification si épaisseur disponible
    if t_from_internal:
        st.info(f"Épaisseur calculée pour pression interne : {t_from_internal:.2f} mm (Rayon : {R_from_internal:.1f} mm)")
    
    # Définition des étapes (simplifiées pour les tubes)
    steps = [
        "Paramètres d'entrée",
        "Calculs géométriques", 
        "Facteur A (Abaques)",
        "Facteur B (Abaques)",
        "Pression admissible",
        "Vérification"
    ]
    
    # Indicateur de progression
    st.markdown("**Progression :**")
    progress_html = '<div class="progress-bar">'
    for i, step in enumerate(steps):
        if i <= st.session_state.tube_external_step:
            progress_html += f'<span class="progress-step progress-active">{i+1}. {step}</span>'
        else:
            progress_html += f'<span class="progress-step progress-inactive">{i+1}. {step}</span>'
    progress_html += '</div>'
    st.markdown(progress_html, unsafe_allow_html=True)
    
    st.markdown(f"**Étape {st.session_state.tube_external_step + 1}/{len(steps)} :** {steps[st.session_state.tube_external_step]}")
    
    # ÉTAPE 1: Paramètres d'entrée
    if st.session_state.tube_external_step == 0:
        st.markdown("### Étape 1: Paramètres d'entrée")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Paramètres de charge**")
            
            P_ext = st.number_input(
                "Pression externe de calcul P (MPa)",
                value=st.session_state.tube_external_results.get('P_ext', 0.1),
                min_value=0.000,
                max_value=2000.0,
                format="%.3f",
                key="tube_ext_P_ext"
            )
            
            R = st.number_input(
                "Rayon intérieur R (mm)",
                value=st.session_state.tube_external_results.get('R', R_from_internal if R_from_internal else 25.0),
                min_value=0.0,
                max_value=500000.0,
                key="tube_ext_R"
            )
            
            L = st.number_input(
                "Longueur non supportée L (mm)",
                value=st.session_state.tube_external_results.get('L', 1000.0),
                min_value=0.0,
                max_value=100000.0,
                key="tube_ext_L"
            )
        
        with col2:
            st.markdown("**Matériau et épaisseur**")
            
            # Choix d'épaisseur
            use_internal = st.checkbox(
                "Utiliser épaisseur du calcul interne",
                value=t_from_internal is not None,
                disabled=t_from_internal is None,
                key="tube_ext_use_internal"
            )
            
            if use_internal and t_from_internal:
                t = t_from_internal
                st.write(f"Épaisseur utilisée : {t:.2f} mm")
            else:
                t = st.number_input(
                    "Épaisseur de paroi t (mm)",
                    value=st.session_state.tube_external_results.get('t', 3.0),
                    min_value=0.0,
                    max_value=200000.0,
                    key="tube_ext_t"
                )
            
            # Note sur le nombre de tubes
            tube_count = st.session_state.get('stored_tube_count', 1)
            st.info(f"Calcul pour {tube_count} tubes identiques")
        
        # Bouton pour passer à l'étape suivante
        if st.button("Étape suivante", use_container_width=True, type="primary", key="tube_ext_step_1"):
            st.session_state.tube_external_results.update({
                'P_ext': P_ext,
                'R': R,
                'L': L,
                't': t
            })
            st.session_state.tube_external_step = 1
            st.rerun()
    
    # ÉTAPE 2: Calculs géométriques
    elif st.session_state.tube_external_step == 1:
        st.markdown("### Étape 2: Calculs géométriques")
        
        results = st.session_state.tube_external_results
        
        # Calculs
        Do = 2 * (results['R'] + results['t'])
        Do_over_t = Do / results['t']
        L_over_Do = results['L'] / Do
        
        # Affichage des résultats
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Paramètres utilisés**")
            st.write(f"Rayon intérieur : {results['R']} mm")
            st.write(f"Épaisseur : {results['t']} mm")
            st.write(f"Longueur : {results['L']} mm")
            
            st.markdown("**Calcul du diamètre extérieur :**")
            st.write(f"Do = 2 × (R + t) = 2 × ({results['R']} + {results['t']}) = {Do:.1f} mm")
        
        with col2:
            st.markdown("**Rapports calculés**")
            
            st.metric("Rapport Do/t", f"{Do_over_t:.2f}")
            st.metric("Rapport L/Do", f"{L_over_Do:.4f}")
            st.metric("Diamètre extérieur Do", f"{Do:.1f} mm")
            
            # Note sur les tubes
            tube_count = st.session_state.get('stored_tube_count', 1)
            st.info(f"Valable pour {tube_count} tubes")
        
        # Sauvegarder les résultats
        st.session_state.tube_external_results.update({
            'Do': Do,
            'Do_over_t': Do_over_t,
            'L_over_Do': L_over_Do
        })
        
        # Boutons de navigation
        col_btn1, col_btn2 = st.columns(2)
        with col_btn1:
            if st.button("Étape précédente", use_container_width=True, key="tube_ext_prev_2"):
                st.session_state.tube_external_step = 0
                st.rerun()
        with col_btn2:
            if st.button("Étape suivante", use_container_width=True, type="primary", key="tube_ext_next_2"):
                st.session_state.tube_external_step = 2
                st.rerun()
    
    # ÉTAPE 3: Détermination du facteur A (version simplifiée)
    elif st.session_state.tube_external_step == 2:
        st.markdown("### Étape 3: Détermination du facteur A")
        
        results = st.session_state.tube_external_results
        Do_over_t = results['Do_over_t']
        L_over_Do_original = results['L_over_Do']
        
        # Application des limites ASME selon UG-28
        L_over_Do_clamped = max(0.05, min(50.0, L_over_Do_original))
        
        # Détermination de la page d'abaque
        if L_over_Do_clamped <= 1.2:
            page_abaque = 749
        else:
            page_abaque = 748





        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Procédure ASME (identique aux viroles) :**")
            st.markdown("""
            1. **Utiliser l'abaque géométrique Fig. G**
            2. **Entrer avec L/Do** (limité entre 0.05 et 50)
            3. **Se déplacer horizontalement** jusqu'à la ligne Do/t
            4. **Se déplacer verticalement vers le bas** pour lire A
            """)
            
            st.markdown(f"""
            **Valeurs pour l'abaque :**
            - L/Do = {L_over_Do_clamped:.4f}
            - Do/t = {Do_over_t:.2f}
            """)
            # Détermination de la page
            if L_over_Do_original < 0.05:
                st.warning(f"L/Do = {L_over_Do_original:.4f} < 0.05 → Valeur limitée à 0.05")
            elif L_over_Do_original > 50:
                st.warning(f"L/Do = {L_over_Do_original:.4f} > 50 → Valeur limitée à 50")
            
            st.info(f"**Utiliser page {page_abaque}** de l'abaque ASME")        


        with col2:
            A_factor = st.number_input(
                "Facteur A (lu depuis l'abaque Fig. G)",
                value=st.session_state.tube_external_results.get('A_factor', 0.0001),
                min_value=0.0000001,
                max_value=1.0,
                step=0.0001,
                format="%.6f",
                key="tube_ext_A_factor"
            )
        
        # Sauvegarder les résultats
        st.session_state.tube_external_results.update({
            'A_factor': A_factor,
            'L_over_Do_clamped': L_over_Do_clamped
        })
        
        # Boutons de navigation
        col_btn1, col_btn2 = st.columns(2)
        with col_btn1:
            if st.button("Étape précédente", use_container_width=True, key="tube_ext_prev_3"):
                st.session_state.tube_external_step = 1
                st.rerun()
        with col_btn2:
            if st.button("Étape suivante", use_container_width=True, type="primary", key="tube_ext_next_3"):
                st.session_state.tube_external_step = 3
                st.rerun()
    
    # ÉTAPE 4: Détermination du facteur B (version simplifiée)
    elif st.session_state.tube_external_step == 3:
        st.markdown("### Étape 4: Détermination du facteur B")
        
        results = st.session_state.tube_external_results
        A_factor = results['A_factor']
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Même procédure que pour les viroles**")
            
            material_ref = st.text_input(
                "Référence matériau",
                value=st.session_state.tube_external_results.get('material_ref', 'SA-516 Gr 70'),
                key="tube_ext_material_ref"
            )
            
            temperature = st.number_input(
                "Température de calcul (°C)",
                value=st.session_state.tube_external_results.get('temperature', 20.0),
                key="tube_ext_temperature"
            )
            
            st.write(f"**Valeur A :** {A_factor:.6f}")
        
        with col2:
            method = st.radio(
                "Position de A sur l'abaque matériau",
                [
                    "A est sur la courbe matériau → lire B",
                    "A est à gauche de la courbe → utiliser formule Pa avec A"
                ],
                key="tube_ext_method_choice"
            )
            
            if method.startswith("A est sur la courbe"):
                B_factor = st.number_input(
                    "Facteur B (lu depuis l'abaque matériau)",
                    value=st.session_state.tube_external_results.get('B_factor', 10000.0),
                    min_value=0.0,
                    max_value=50000.0,
                    key="tube_ext_B_factor"
                )
                use_A_formula = False
                
            else:
                st.info("A est à gauche → formule avec module E")
                
                E_modulus = st.number_input(
                    "Module d'élasticité E (MPa)",
                    value=st.session_state.tube_external_results.get('E_modulus', 200000.0),
                    min_value=100000.0,
                    max_value=300000.0,
                    key="tube_ext_E_modulus"
                )
                
                B_factor = None
                use_A_formula = True
        
        # Sauvegarder les paramètres
        update_data = {
            'material_ref': material_ref,
            'temperature': temperature,
            'B_factor': B_factor,
            'use_A_formula': use_A_formula
        }
        
        if use_A_formula:
            update_data['E_modulus'] = E_modulus
            
        st.session_state.tube_external_results.update(update_data)
        
        # Boutons de navigation
        col_btn1, col_btn2 = st.columns(2)
        with col_btn1:
            if st.button("Étape précédente", use_container_width=True, key="tube_ext_prev_4"):
                st.session_state.tube_external_step = 2
                st.rerun()
        with col_btn2:
            if st.button("Étape suivante", use_container_width=True, type="primary", key="tube_ext_next_4"):
                st.session_state.tube_external_step = 4
                st.rerun()
    
    # ÉTAPE 5: Calcul de la pression admissible
    elif st.session_state.tube_external_step == 4:
        st.markdown("### Étape 5: Calcul de la pression admissible")
        
        results = st.session_state.tube_external_results
        Do_over_t = results['Do_over_t']
        A_factor = results['A_factor']
        use_A_formula = results['use_A_formula']
        
        if use_A_formula:
            # Cas où A est à gauche de la courbe matériau
            E_modulus = results['E_modulus']
            Pa_final = (2 * A_factor * E_modulus) / (3 * Do_over_t)
            
            st.markdown("**Formule utilisée (A à gauche de la courbe matériau) :**")
            st.code(f"""
Pa = (2 × A × E) / (3 × Do/t)
Pa = (2 × {A_factor:.6f} × {E_modulus}) / (3 × {Do_over_t:.2f})
Pa = {Pa_final:.6f} MPa
            """)
            
            method_used = "Formule avec facteur A"
            
        else:
            # Cas normal avec facteur B disponible
            B_factor = results['B_factor']
            Pa_final = (4 * B_factor) / (3 * Do_over_t)
            
            st.markdown("**Formule utilisée (facteur B disponible) :**")
            st.code(f"""
Pa = 4 × B / 3 × (Do/t)
Pa = (4 × {B_factor}) / (3 × {Do_over_t:.2f})
Pa = {Pa_final:.6f} MPa
            """)
            
            method_used = "Formule avec facteur B"
        
        st.success(f"**Pression admissible Pa = {Pa_final:.6f} MPa**")
        
        # Note sur les tubes
        tube_count = st.session_state.get('stored_tube_count', 1)
        st.info(f"**Valable pour chacun des {tube_count} tubes**")
        
        # Sauvegarder les résultats
        st.session_state.tube_external_results.update({
            'Pa_final': Pa_final,
            'method_used': method_used
        })
        
        # Boutons de navigation
        col_btn1, col_btn2 = st.columns(2)
        with col_btn1:
            if st.button("Étape précédente", use_container_width=True, key="tube_ext_prev_5"):
                st.session_state.tube_external_step = 3
                st.rerun()
        with col_btn2:
            if st.button("Étape suivante", use_container_width=True, type="primary", key="tube_ext_next_5"):
                st.session_state.tube_external_step = 5
                st.rerun()
    
    # ÉTAPE 6: Vérification finale
    elif st.session_state.tube_external_step == 5:
        st.markdown("### Étape 6: Vérification finale")
        
        results = st.session_state.tube_external_results
        P_ext = results['P_ext']
        Pa_final = results['Pa_final']
        tube_count = st.session_state.get('stored_tube_count', 1)
        
        # Vérifications
        pressure_ok = Pa_final >= P_ext
        utilization = (P_ext / Pa_final) * 100 if Pa_final > 0 else float('inf')
        
        # Affichage des résultats
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Comparaison des pressions**")
            
            st.metric("Pression appliquée", f"{P_ext:.4f} MPa")
            st.metric("Pression admissible", f"{Pa_final:.4f} MPa")
            st.metric("Nombre de tubes", f"{tube_count}")
            
        with col2:
            if pressure_ok:
                st.success(f"**CONFORME** - Les tubes résistent à la pression externe")
                st.write(f"Taux d'utilisation : {utilization:.1f}%")
                st.write(f"**Valable pour les {tube_count} tubes identiques**")
                
                if utilization > 90:
                    st.warning("Taux d'utilisation élevé (>90%)")
                elif utilization < 50:
                    st.info("Design conservateur")
            else:
                st.error(f"**NON CONFORME** - Les tubes ne résistent pas")
                st.write(f"Dépassement : {utilization - 100:.1f}%")
                st.write(f"**Problème sur les {tube_count} tubes**")
        
        # Résumé complet
        with st.expander("Détails complets du calcul", expanded=False):
            st.markdown(f"""
            **PARAMÈTRES :**
            - Pression externe : {results['P_ext']:.4f} MPa
            - Rayon intérieur : {results['R']:.1f} mm
            - Longueur : {results['L']:.1f} mm
            - Épaisseur : {results['t']:.2f} mm
            - Nombre de tubes : {tube_count}
            
            **CALCULS GÉOMÉTRIQUES :**
            - Do : {results['Do']:.1f} mm
            - Do/t : {results['Do_over_t']:.2f}
            - L/Do : {results['L_over_Do']:.4f}
            - L/Do utilisé : {results['L_over_Do_clamped']:.4f}
            
            **FACTEURS ASME :**
            - Facteur A : {results['A_factor']:.6f}
            - Facteur B : {results.get('B_factor', 'N/A')}
            - Méthode : {results['method_used']}
            
            **RÉSULTAT FINAL :**
            - Pression admissible : {Pa_final:.6f} MPa
            - Status : {'CONFORME' if pressure_ok else 'NON CONFORME'}
            - Applicable à {tube_count} tubes identiques
            """)
        
        # Sauvegarder les résultats finaux
        st.session_state.tube_external_results.update({
            'pressure_ok': pressure_ok,
            'utilization': utilization,
            'final_verification_complete': True
        })
        
        # Boutons de navigation
        col_btn1, col_btn2 = st.columns(2)
        with col_btn1:
            if st.button("Étape précédente", use_container_width=True, key="tube_ext_prev_6"):
                st.session_state.tube_external_step = 4
                st.rerun()
        with col_btn2:
            if st.button("Calcul terminé", use_container_width=True, type="primary", key="tube_ext_finish"):
                st.success("Calcul de pression externe pour tubes terminé avec succès !")

# ================================
# FONCTIONS DE CALCUL FONDS
# ================================

def fond_elliptique_calculation():
    """Calcul de fond elliptique selon ASME UG-32 - VERSION COMPLÈTE"""
    
    st.markdown("""
    <div class="component-card">
        <h2>Dimensionnement de Fond Ellipsoïdal</h2>
        <p><strong>Application :</strong> Dimensionnement des fonds ellipsoïdaux sous pression interne et externe</p>
        <p><strong>Méthodologie :</strong> Calcul séquentiel face concave puis face convexe</p>
    </div>
    """, unsafe_allow_html=True)
    
    # ÉTAPE 1: CALCUL FACE CONCAVE
    st.markdown("## ÉTAPE 1 : Calcul sous pression sur la face concave")
    
    # Paramètres d'entrée pour le fond ellipsoïdal
    st.markdown("### Paramètres d'entrée")
    
    col_input1, col_input2 = st.columns(2)
    
    with col_input1:
        P = st.number_input("Pression interne de calcul (MPa)", value=0.7, min_value=0.01, max_value=50.0, step=0.1, key="ellip_P")
        D = st.number_input("Diamètre intérieur du fond (mm)", value=2868.0, min_value=100.0, max_value=5000.0, step=10.0, key="ellip_D")
        h = st.number_input(
            "Distance d'extension du nozzle au-delà de la surface intérieure de la paroi du récipient (UG-37.1 page 42) (mm)",
            value=718.0, min_value=50.0, max_value=718.0, step=10.0, key="ellip_h")
    
    with col_input2:
        S = st.number_input("Contrainte admissible (MPa)", value=118.0, min_value=50.0, max_value=500.0, step=1.0, key="ellip_S")
        E = st.number_input("Coefficient de soudure", value=0.85, min_value=0.7, max_value=1.0, step=0.05, key="ellip_E")
        t_s = st.number_input("Épaisseur nominale du fond (mm)", value=16.0, min_value=1.0, max_value=200.0, step=0.1, key="ellip_ts")
    
    # Calcul du rapport D/(2h) et demande de K1
    K1_ratio = D / (2 * h)
    st.markdown(f"### Rapport D/(2h) pour calculer K1 : ")
    st.latex(rf"\frac{{D}}{{2h}} = \frac{{{D:.2f}}}{{2 \times {h:.2f}}} = {K1_ratio:.2f}")
    K1 = st.number_input(
        "Valeur de K1 (Utilisez le résultat du calcul D/2h affiché ci-dessus, puis, à partir du tableau UG-37 (page 43 du Code ASME Division 8), déterminez la valeur de K1 et entrez-la dans la barre suivante.)",
        value=0.898, min_value=0.0, key="ellip_K1_concave")
    
    # Calcul de L
    L = D * K1
    st.markdown("### Calcul de la longueur L :")
    st.latex(r"L = D \cdot K_1 = " + f"{D} \cdot {K1} = {L:.2f}\ \mathrm{{mm}}")
    
    # Vérification de la condition t_s / L
    ratio = t_s / L
    st.markdown("### Vérification de la condition \\( t_s / L \\) :")
    st.latex(rf"\frac{{t_s}}{{L}} = \frac{{{t_s:.2f}}}{{{L:.2f}}} = {ratio:.4f}")
    
    # Calcul de l'épaisseur minimale face concave
    if ratio >= 0.002:
        t_min_concave = (P * D) / (2 * S * E - 0.2 * P)
        st.success(f"Épaisseur minimale face concave : t_min = {t_min_concave:.2f} mm")
        condition_verified = True
    else:
        K = (1 / 6) * (2 + (D / (2 * h)) ** 2)
        t_min_concave = (P * D * K) / (2 * S * E - 0.2 * P)
        st.warning(f"Condition géométrique non vérifiée. Épaisseur minimale face concave : t_min = {t_min_concave:.2f} mm")
        condition_verified = False
    
    # Détails des calculs face concave
    details_concave = f"""
    ## **CALCUL SOUS PRESSION SUR LA FACE CONCAVE (UG-32)**

    ### **DONNÉES D'ENTRÉE**
    - Pression de calcul : P = {P:.2f} MPa
    - Diamètre intérieur : D = {D:.0f} mm
    - Extension du nozzle : h = {h:.0f} mm
    - Épaisseur nominale : t_s = {t_s:.2f} mm
    - Contrainte admissible : S = {S:.0f} MPa
    - Coefficient de soudure : E = {E:.2f}

    ---

    ### **1. CALCUL DE L**
    **Formule :** L = D × K₁

    **Rapport D/(2h) :** {D:.0f}/(2 × {h:.0f}) = **{K1_ratio:.2f}**

    *Ce rapport sert à déterminer K₁ dans le tableau UG-37 page 43*
    - K₁ = {K1:.2f}

    **Calcul :** L = {D:.0f} × {K1:.2f} = **{L:.2f} mm**

    ---

    ### **2. VÉRIFICATION CONDITION t_s/L**
    **Formule :** t_s/L ≥ 0.002

    **Calcul :** {t_s:.2f}/{L:.2f} = **{ratio:.4f}**

    **Résultat :** {' Condition vérifiée' if condition_verified else ' Condition non vérifiée'}

    ---

    ### **3. ÉPAISSEUR MINIMALE**
    """

    if condition_verified:
        details_concave += f"""
        **Formule :** t_min = (P × D) / (2SE - 0.2P)

        **Substitution :**
        t_min = ({P:.2f} × {D:.0f})/(2 × {S:.0f} × {E:.2f} - 0.2 × {P:.2f})
        t_min = {t_min_concave:.2f} mm
        """
    else:
        K = (1 / 6) * (2 + (D / (2 * h)) ** 2)
        details_concave += f"""
        **Formule alternative :** t_min = (P × D × K)/(2SE - 0.2P)

        **Calcul du facteur K :**
        K = (1/6)(2 + (D/2h)²) = (1/6)(2 + {K1_ratio:.2f}²) = **{K:.4f}**

        **Substitution :**
        t_min = ({P:.2f} × {D:.0f} × {K:.4f})/(2 × {S:.0f} × {E:.2f} - 0.2 × {P:.2f})
        t_min = **{t_min_concave:.2f} mm**
        """

    with st.expander("Détails calcul face concave"):
        st.markdown(details_concave)

    # Séparateur visuel
    st.markdown("---")

    # ÉTAPE 2: CALCUL FACE CONVEXE
    st.markdown("## ÉTAPE 2 : Calcul sous pression sur la face convexe")

    # Paramètres supplémentaires pour la face convexe
    st.markdown("### Paramètres d'entrée")
    col_conv1, col_conv2 = st.columns(2)

    with col_conv1:
        P_ext = st.number_input("Pression externe (MPa)", value=0.1, min_value=0.01, max_value=50.0, step=0.1, key="ellip_P_ext")
        D_0 = st.number_input("Diamètre extérieur du fond (mm)", value=2900.0, min_value=100.0, max_value=5000.0, step=10.0, key="ellip_D0")
        h_0 = st.number_input("Profondeur du fond (mm)", value=718.0, min_value=50.0, max_value=1000.0, step=10.0, key="ellip_h0")

    with col_conv2:
        st.markdown("**Valeurs utilisées de l'étape 1:**")
        st.markdown(f"- Contrainte admissible : {S:.0f} MPa")
        st.markdown(f"- Épaisseur calculée : {t_min_concave:.2f} mm")
        st.markdown(f"- Coefficient E : 1")

    # CALCUL ta (UG-33.1(a))
    st.markdown("### Calcul de l'épaisseur t_a (UG-33.1(a))")
    st.info("**Note :** Pour le calcul de tₐ, on applique la procédure du paragraphe UG-32 pour les fonds soumis à une pression sur la face concave, en utilisant une pression de calcul égale à 1,67 fois celle appliquée sur la face convexe, avec un coefficient d'efficacité de joint E = 1,00.")
    Pn = 1.67 * P_ext
    st.markdown(f"**Pression nominale :** Pn = 1.67 × {P_ext:.2f} = **{Pn:.2f} MPa**")

    # Réutilisation des calculs de la face concave
    ratio_ta = t_min_concave / L
    st.markdown(f"**Vérification t/L :** {t_min_concave:.2f}/{L:.2f} = **{ratio_ta:.4f}**")

    if ratio_ta >= 0.002:
        ta = (Pn * D) / (2 * S * E - 0.2 * Pn)
        st.success(f"Épaisseur t_a : {ta:.2f} mm")
        ta_condition = True
    else:
        K_ta = (1 / 6) * (2 + (D / (2 * h)) ** 2)
        ta = (Pn * D * K_ta) / (2 * S * E - 0.2 * Pn)
        st.warning(f"Épaisseur t_a (méthode alternative) : {ta:.2f} mm")
        ta_condition = False

    # CALCUL tb (UG-33.1(b))
    st.markdown("### Calcul de l'épaisseur t_b (UG-33.1(b))")

    # Calcul du rapport D_0/(2h_0)
    K0_ratio = D_0 / (2 * h_0)
    st.markdown(f"**Rapport D₀/(2h₀) :** {D_0:.0f}/(2 × {h_0:.0f}) = **{K0_ratio:.2f}**")

    K0 = st.number_input("Valeur de K₀ (tableau UG-33.1 page 31)", value=1.0, min_value=0.0, key="ellip_K0_convexe")

    # Calcul de R₀
    R0 = D_0 * K0
    st.markdown(f"**Rayon R₀ :** R₀ = **{R0:.2f} mm**")

    # Utilisation de l'épaisseur calculée de la face concave
    t_utilise = t_min_concave
    st.markdown(f"**Épaisseur utilisée :** t = {t_utilise:.2f} mm (de l'étape 1)")

    # Calcul du facteur A
    A = 0.125 / (R0 / t_utilise)
    st.markdown(f"**Facteur A :** A = **{A:.4f}**")

    # Choix de la courbe
    st.markdown("### Détermination de la pression admissible")
    option = st.radio("Position du point A sur la courbe matériau/température :",
                      ("A est dans l'intervalle des courbes",
                       "A dépasse la courbe (à droite)",
                       "A est en dessous de la courbe (à gauche)"),
                      key="ellip_courbe_option")

    # Initialisation de Pa et tb
    Pa = 0.0
    tb = t_utilise  # Initialisation avec l'épaisseur de base

    if option == "A est dans l'intervalle des courbes":
        B = st.number_input("Valeur de B extraite de la courbe subpart 3 du code ASME division 2 (MPa)", 
                           value=58.45, min_value=0.01, key="ellip_B_value_1")
        Pa = B / (R0 / t_utilise)
        st.success(f"Pression admissible Pa : {Pa:.2f} MPa")

        # Vérification et calcul de tb
        if Pa >= P_ext:
            tb = t_utilise
            st.success(f"Épaisseur tb suffisante : {tb:.2f} mm")
        else:
            # Calcul de l'épaisseur nécessaire
            t_temp = t_utilise
            while Pa < P_ext:
                t_temp += 2
                Pa = B / (R0 / t_temp)
            tb = t_temp
            st.warning(f"Épaisseur tb ajustée : {tb:.2f} mm")

    elif option == "A dépasse la courbe (à droite)":
        st.info("Prolongement horizontal de l'extrémité supérieure de la courbe")
        B = st.number_input("Valeur de B extraite de la courbe subpart 3 du code ASME division 2 (dernier point de la courbe) (MPa)", 
                           value=1.0, min_value=0.01, key="ellip_B_value_2")
        Pa = B / (R0 / t_utilise)
        st.success(f"Pression admissible Pa : {Pa:.2f} MPa")

        # Vérification et calcul de tb
        if Pa >= P_ext:
            tb = t_utilise
            st.success(f"Épaisseur tb suffisante : {tb:.2f} mm")
        else:
            # Calcul de l'épaisseur nécessaire
            t_temp = t_utilise
            while Pa < P_ext:
                t_temp += 2
                Pa = B / (R0 / t_temp)
            tb = t_temp
            st.warning(f"Épaisseur tb ajustée : {tb:.2f} mm")

    else:  # "A est en dessous de la courbe (à gauche)"
        # Vérification et calcul de tb avec méthode itérative
        t_temp = t_utilise
        while True:
            Pa = 0.0625 * S * E / (R0 / t_temp) ** 2
            if Pa >= P_ext:
                tb = t_temp
                break
            else:
                t_temp += 2  # Augmenter l'épaisseur par pas de 2mm

        st.success(f"Pression admissible Pa : {Pa:.2f} MPa")
        if tb > t_utilise:
            st.warning(f"Épaisseur tb ajustée : {tb:.2f} mm")
        else:
            st.success(f"Épaisseur tb suffisante : {tb:.2f} mm")

    # CALCUL DE L'ÉPAISSEUR FACE CONVEXE
    t_min_convexe = max(ta, tb)
    st.markdown(f"### Épaisseur minimale face convexe :")
    st.latex(r"t_{\text{convexe}} = \max(t_a,\ t_b) = " + f"\\max({ta:.2f},\\ {tb:.2f}) = {t_min_convexe:.2f}\\ \\mathrm{{mm}}")

    # RÉSULTAT FINAL
    st.markdown("## RÉSULTAT FINAL")
    t_min_final = max(t_min_concave, t_min_convexe)

    col_res1, col_res2, col_res3 = st.columns(3)
    with col_res1:
        st.metric("Épaisseur face concave", f"{t_min_concave:.2f} mm")
    with col_res2:
        st.metric("Épaisseur face convexe", f"{t_min_convexe:.2f} mm")
        st.caption(f"ta: {ta:.2f} mm, tb: {tb:.2f} mm")
    with col_res3:
        st.metric("ÉPAISSEUR MINIMALE FINALE", f"{t_min_final:.2f} mm")

    st.markdown(f"### Calcul de l'épaisseur minimale finale :")
    st.latex(r"t_{\text{min final}} = \max(t_{\text{concave}},\ t_{\text{convexe}}) = " +
             f"\\max({t_min_concave:.2f},\\ {t_min_convexe:.2f}) = {t_min_final:.2f}\\ \\mathrm{{mm}}")

    # SAUVEGARDE DES RÉSULTATS TEMPORAIRES (SANS ENREGISTRER DANS LE PROJET)
    st.session_state['fond_elliptique_results_temp'] = {
        'P': P,
        'P_ext': P_ext,
        'D': D,
        'D_0': D_0,
        'h': h,
        'h_0': h_0,
        'S': S,
        'E': E,
        't_s': t_s,
        'K1': K1,
        'K0': K0,
        't_min_concave': t_min_concave,
        'ta': ta,
        'tb': tb,
        't_min_convexe': t_min_convexe,
        't_min_final': t_min_final,
        'Pa': Pa,
        'verification_ok': Pa >= P_ext
    }
    
    # BOUTON DE VALIDATION POUR SAUVEGARDER
    st.markdown("---")
    st.markdown("### ✅ Validation du calcul")
    
    if st.button("🔒 VALIDER ET SAUVEGARDER CE CALCUL", 
                 use_container_width=True, 
                 type="primary",
                 key="validate_elliptique"):
        
        # Sauvegarder définitivement
        st.session_state['fond_elliptique_results'] = st.session_state['fond_elliptique_results_temp']
        
        fond_name = st.session_state.get('stored_fond_name', f'Fond_Elliptique_{datetime.now().strftime("%H%M%S")}')
        fond_type = st.session_state.get('stored_fond_type', 'Fond elliptique')
        
        fond_data = {
            'name': fond_name,
            'type': fond_type,
            'results': st.session_state['fond_elliptique_results'],
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        # Ajouter au projet
        if 'project_fonds' not in st.session_state:
            st.session_state.project_fonds = []
        st.session_state.project_fonds.append(fond_data)
        
        st.success(f"✅ **Calcul validé et sauvegardé !** Fond '{fond_name}' ajouté au projet")
        st.info(f" Votre projet contient maintenant {len(st.session_state.project_fonds)} fond(s)")
         
    
    else:
        st.info("ℹ️ **Calcul en cours...** Modifiez les paramètres si nécessaire, puis cliquez sur 'VALIDER' pour sauvegarder")


def fond_torisphérique_calculation():
    """Calcul de fond torisphérique selon ASME UG-32 - VERSION COMPLÈTE"""
    
    st.markdown("""
    <div class="component-card">
        <h2>Dimensionnement de Fond Torisphérique</h2>
        <p><strong>Application :</strong> Dimensionnement des fonds torisphériques sous pression interne et externe</p>
        <p><strong>Méthodologie :</strong> Calcul séquentiel face concave puis face convexe</p>
    </div>
    """, unsafe_allow_html=True)

    # ÉTAPE 1: CALCUL FACE CONCAVE
    st.markdown("## ÉTAPE 1 : Calcul sous pression sur la face concave")

    # Paramètres d'entrée pour le fond torisphérique
    st.markdown("### Paramètres d'entrée")

    col_input1, col_input2 = st.columns(2)

    with col_input1:
        P = st.number_input("Pression de calcul (MPa)", value=1.0, min_value=0.01, max_value=50000.0, key="tori_P")
        D = st.number_input("Diamètre intérieur du fond (mm)", value=1000.0, min_value=100.0, max_value=500000.0, key="tori_D")
        L = st.number_input("Rayon intérieur de calotte (mm)", value=1000.0, min_value=100.0, max_value=50000.0, key="tori_L")
        r = st.number_input("Rayon de raccordement (knuckle radius) (mm)", value=60.0, min_value=10.0, max_value=500.0, key="tori_r")

    with col_input2:
        Su = st.number_input("Résistance à la traction Su (MPa)", value=1.0, min_value=1.0, max_value=80000.0, key="tori_Su")

        # Détermination automatique de S en fonction de Su
        if Su >= 500:
            S_effective = 150.0
            st.warning(f"Su ≥ 500 MPa : Contrainte admissible fixée automatiquement à S = 150 MPa")
            S = st.number_input("Contrainte admissible (MPa)", value=150.0, min_value=150.0, max_value=150.0, disabled=True, 
                               help="Valeur automatique car Su ≥ 500 MPa", key="tori_S_fixed")
        else:
            S_effective = st.number_input("Contrainte admissible (MPa)", value=1.0, min_value=1.0, max_value=5000.0, key="tori_S_var")
            S = S_effective
            st.success(f"Su < 500 MPa : Contrainte admissible S = {S_effective:.0f} MPa")

        E = st.number_input("Coefficient de soudure", value=1.0, min_value=0.1, max_value=1.0, key="tori_E")
        t_s = st.number_input("Épaisseur nominale du fond (mm)", value=1.0, min_value=1.0, max_value=2000.0, key="tori_ts")

    # Vérification de la condition t_s / L
    ratio = t_s / L
    st.markdown("### Vérification de la condition \\( t_s / L \\) :")
    st.latex(rf"\frac{{t_s}}{{L}} = \frac{{{t_s:.2f}}}{{{L:.2f}}} = {ratio:.4f}")

    # Calcul de l'épaisseur minimale face concave
    if ratio >= 0.002:
        t_min_concave = (0.885 * P * L) / (S_effective * E - 0.1 * P)
        st.success(f"Condition vérifiée (t_s/L ≥ 0.002)")
        st.success(f"Épaisseur minimale face concave : t_min = {t_min_concave:.2f} mm")
        condition_verified = True
        calculation_method = "Paroi épaisse"
    else:
        st.warning(f"Condition géométrique non vérifiée (t_s/L < 0.002)")
        st.error("**PAROI MINCE** - Calcul non applicable selon le code ASME")
        t_min_concave = 0  # Valeur par défaut pour éviter les erreurs
        condition_verified = False
        calculation_method = "Paroi mince"

    # Continuer seulement si conditions vérifiées
    if not condition_verified:
        st.error("**Impossible de continuer le calcul - Conditions non vérifiées**")
        st.info("**Solution :** Augmentez l'épaisseur t_s ou réduisez le rayon L pour respecter t_s/L ≥ 0.002")
        
        # Sauvegarde partielle
        st.session_state['fond_torisphérique_results'] = {
            'P': P,
            'D': D,
            'L': L,
            'r': r,
            'S': S,
            'S_effective': S_effective,
            'Su': Su,
            'E': E,
            't_s': t_s,
            't_min_final': 0,
            'condition_verified': False,
            'error_message': 'Calcul non applicable - Paroi mince'
        }
        
        # MESSAGE DE CONFIRMATION
        st.markdown("---")
        fond_name = st.session_state.get('stored_fond_name', f'Fond_Torisphérique_{datetime.now().strftime("%H%M%S")}')
        st.warning(f"⚠️ Fond '{fond_name}' sauvegardé avec erreur (paroi mince)")
        st.info("ℹ️ Cette fonction sera complétée dans une version ultérieure")
        return

    # ÉTAPE 2: CALCUL FACE CONVEXE (identique au fond elliptique)
    st.markdown("## ÉTAPE 2 : Calcul sous pression sur la face convexe")

    # Paramètres supplémentaires pour la face convexe
    st.markdown("### Paramètres d'entrée")
    col_conv1, col_conv2 = st.columns(2)

    with col_conv1:
        P_ext = st.number_input("Pression externe (MPa)", value=1.0, min_value=0.01, max_value=50.0, step=0.1, key="tori_P_ext")
        D_0 = st.number_input("Diamètre extérieur du fond (mm)", value=1020.0, min_value=100.0, max_value=5000.0, step=10.0, key="tori_D0")
        h_0 = st.number_input("Profondeur du fond (mm)", value=200.0, min_value=50.0, max_value=1000.0, step=10.0, key="tori_h0")

    with col_conv2:
        st.markdown("**Valeurs utilisées de l'étape 1:**")
        st.markdown(f"- Contrainte admissible : {S_effective:.0f} MPa")
        st.markdown(f"- Épaisseur calculée : {t_min_concave:.2f} mm")
        st.markdown(f"- Coefficient E : {E:.2f}")

    # CALCUL ta (UG-33.1(a))
    st.markdown("### Calcul de l'épaisseur t_a (UG-33.1(a))")
    st.info("**Note :** Pour le calcul de tₐ, on applique la même procédure que pour la face concave, en utilisant une pression de calcul égale à 1,67 fois celle appliquée sur la face convexe, avec un coefficient d'efficacité de joint E = 1,00.")

    Pn = 1.67 * P_ext
    st.markdown(f"**Pression nominale :** Pn = 1.67 × {P_ext:.2f} = **{Pn:.2f} MPa**")

    # Vérification de la condition pour ta
    ratio_ta = t_min_concave / L
    st.markdown(f"**Vérification t/L :** {t_min_concave:.2f}/{L:.2f} = **{ratio_ta:.4f}**")

    if ratio_ta >= 0.002:
        ta = (0.885 * Pn * L) / (S_effective * 1.0 - 0.1 * Pn)  # E = 1.0 pour ta
        st.success(f"Épaisseur t_a : {ta:.2f} mm")
        ta_condition = True
    else:
        st.error("Condition non vérifiée pour t_a - Paroi mince")
        ta = 0
        ta_condition = False

    # CALCUL tb (UG-33.1(b)) - identique au fond elliptique
    st.markdown("### Calcul de l'épaisseur t_b (UG-33.1(b))")

    # Calcul du rapport D_0/(2h_0)
    K0_ratio = D_0 / (2 * h_0)
    st.markdown(f"**Rapport D₀/(2h₀) :** {D_0:.0f}/(2 × {h_0:.0f}) = **{K0_ratio:.2f}**")

    K0 = st.number_input("Valeur de K₀ (tableau UG-33.1 page 31)", value=1.0, min_value=0.0, key="tori_K0")

    # Calcul de R₀
    R0 = D_0 * K0
    st.markdown(f"**Rayon R₀ :** R₀ = **{R0:.2f} mm**")

    # Utilisation de l'épaisseur calculée de la face concave
    t_utilise = t_min_concave
    st.markdown(f"**Épaisseur utilisée :** t = {t_utilise:.2f} mm (de l'étape 1)")

    # Calcul du facteur A
    A = 0.125 / (R0 / t_utilise)
    st.markdown(f"**Facteur A :** A = **{A:.4f}**")

    # Choix de la courbe
    st.markdown("### Détermination de la pression admissible")
    option = st.radio("Position du point A sur la courbe matériau/température :",
                      ("A est dans l'intervalle des courbes",
                       "A dépasse la courbe (à droite)",
                       "A est en dessous de la courbe (à gauche)"),
                      key="tori_courbe_option")

    # Initialisation de Pa et tb
    Pa = 0.0
    tb = t_utilise

    if option == "A est dans l'intervalle des courbes":
        B = st.number_input("Valeur de B extraite de la courbe subpart 3 du code ASME division 2 (MPa)",
                           value=1.0, min_value=0.01, key="tori_B_value_1")
        Pa = B / (R0 / t_utilise)
        st.success(f"Pression admissible Pa : {Pa:.2f} MPa")

        if Pa >= P_ext:
            tb = t_utilise
            st.success(f"Épaisseur tb suffisante : {tb:.2f} mm")
        else:
            t_temp = t_utilise
            while Pa < P_ext:
                t_temp += 2
                Pa = B / (R0 / t_temp)
            tb = t_temp
            st.warning(f"Épaisseur tb ajustée : {tb:.2f} mm")

    elif option == "A dépasse la courbe (à droite)":
        st.info("Prolongement horizontal de l'extrémité supérieure de la courbe")
        B = st.number_input("Valeur de B extraite de la courbe subpart 3 du code ASME division 2 (dernier point de la courbe) (MPa)",
                           value=1.0, min_value=0.01, key="tori_B_value_2")
        Pa = B / (R0 / t_utilise)
        st.success(f"Pression admissible Pa : {Pa:.2f} MPa")

        if Pa >= P_ext:
            tb = t_utilise
            st.success(f"Épaisseur tb suffisante : {tb:.2f} mm")
        else:
            t_temp = t_utilise
            while Pa < P_ext:
                t_temp += 2
                Pa = B / (R0 / t_temp)
            tb = t_temp
            st.warning(f"Épaisseur tb ajustée : {tb:.2f} mm")

    else:  # "A est en dessous de la courbe (à gauche)"
        t_temp = t_utilise
        while True:
            Pa = 0.0625 * S_effective * E / (R0 / t_temp) ** 2
            if Pa >= P_ext:
                tb = t_temp
                break
            else:
                t_temp += 2

        st.success(f"Pression admissible Pa : {Pa:.2f} MPa")
        if tb > t_utilise:
            st.warning(f"Épaisseur tb ajustée : {tb:.2f} mm")
        else:
            st.success(f"Épaisseur tb suffisante : {tb:.2f} mm")

    # CALCUL DE L'ÉPAISSEUR FACE CONVEXE
    if ta_condition:
        t_min_convexe = max(ta, tb)
        st.markdown(f"### Épaisseur minimale face convexe :")
        st.latex(r"t_{\text{convexe}} = \max(t_a,\ t_b) = " + f"\\max({ta:.2f},\\ {tb:.2f}) = {t_min_convexe:.2f}\\ \\mathrm{{mm}}")
    else:
        t_min_convexe = tb
        st.markdown(f"### Épaisseur minimale face convexe :")
        st.latex(r"t_{\text{convexe}} = t_b = " + f"{tb:.2f}\\ \\mathrm{{mm}}")
        st.warning("t_a non calculable (paroi mince)")

    # RÉSULTAT FINAL
    st.markdown("## RÉSULTAT FINAL")
    t_min_final = max(t_min_concave, t_min_convexe)

    col_res1, col_res2, col_res3 = st.columns(3)
    with col_res1:
        st.metric("Épaisseur face concave", f"{t_min_concave:.2f} mm")
    with col_res2:
        st.metric("Épaisseur face convexe", f"{t_min_convexe:.2f} mm")
        if ta_condition:
            st.caption(f"ta: {ta:.2f} mm, tb: {tb:.2f} mm")
        else:
            st.caption(f"ta: Non calculable, tb: {tb:.2f} mm")
    with col_res3:
        st.metric("ÉPAISSEUR MINIMALE FINALE", f"{t_min_final:.2f} mm")

    st.markdown(f"### Calcul de l'épaisseur minimale finale :")
    st.latex(r"t_{\text{min final}} = \max(t_{\text{concave}},\ t_{\text{convexe}}) = " +
             f"\\max({t_min_concave:.2f},\\ {t_min_convexe:.2f}) = {t_min_final:.2f}\\ \\mathrm{{mm}}")

    # ... tout le calcul ...
    
    # SAUVEGARDE TEMPORAIRE
    st.session_state['fond_torisphérique_results_temp'] = {
        'P': P,
        'P_ext': P_ext,
        'D': D,
        'L': L,
        'r': r,
        'S': S,
        'S_effective': S_effective,
        'Su': Su,
        'E': E,
        't_s': t_s,
        'K0': K0,
        't_min_concave': t_min_concave,
        'ta': ta,
        'tb': tb,
        't_min_convexe': t_min_convexe,
        't_min_final': t_min_final,
        'Pa': Pa,
        'verification_ok': Pa >= P_ext,
        'condition_verified': condition_verified,
        'ta_condition': ta_condition,
        'calculation_method': calculation_method
    }
    
    # BOUTON DE VALIDATION
    st.markdown("---")
    st.markdown("### ✅ Validation du calcul")
    
    if st.button("🔒 VALIDER ET SAUVEGARDER CE CALCUL", 
                 use_container_width=True, 
                 type="primary",
                 key="validate_torisphérique"):
        
        st.session_state['fond_torisphérique_results'] = st.session_state['fond_torisphérique_results_temp']
        
        fond_name = st.session_state.get('stored_fond_name', f'Fond_Torisphérique_{datetime.now().strftime("%H%M%S")}')
        fond_type = st.session_state.get('stored_fond_type', 'Fond torisphérique')
        
        fond_data = {
            'name': fond_name,
            'type': fond_type,
            'results': st.session_state['fond_torisphérique_results'],
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        if 'project_fonds' not in st.session_state:
            st.session_state.project_fonds = []
        st.session_state.project_fonds.append(fond_data)
        
        st.success(f"✅ **Calcul validé et sauvegardé !** Fond '{fond_name}' ajouté au projet")
        st.info(f" Projet : {len(st.session_state.project_fonds)} fond(s)")
        
    
    else:
        st.info("ℹ️ **Calcul en cours...** Cliquez sur 'VALIDER' pour sauvegarder définitivement")


def fond_hémisphérique_calculation():
    """Calcul de fond hémisphérique selon ASME UG-27 - VERSION COMPLÈTE"""
    
    st.markdown("""
    <div class="component-card">
        <h2>Dimensionnement de Fond Hémisphérique</h2>
        <p><strong>Application :</strong> Dimensionnement des fonds hémisphériques sous pression interne et externe</p>
        <p><strong>Méthodologie :</strong> Calcul séquentiel face concave puis face convexe</p>
    </div>
    """, unsafe_allow_html=True)

    # ÉTAPE 1: CALCUL FACE CONCAVE
    st.markdown("## ÉTAPE 1 : Calcul sous pression sur la face concave")

    # Paramètres d'entrée pour le fond hémisphérique
    st.markdown("### Paramètres d'entrée")

    col_input1, col_input2 = st.columns(2)

    with col_input1:
        P = st.number_input("Pression de calcul (MPa)", value=1.0, min_value=0.01, max_value=50.0, step=0.1, key="hem_P")
        L = st.number_input("Rayon intérieur du fond hémisphérique L (mm)", value=500.0, min_value=100.0, max_value=5000.0, step=10.0, key="hem_L")
        t_s = st.number_input("Épaisseur nominale du fond (mm)", value=1.0, min_value=1.0, max_value=2000.0, key="hem_ts")

    with col_input2:
        S = st.number_input("Contrainte admissible (MPa)", value=1.0, min_value=1.0, max_value=5000.0, key="hem_S")
        E = st.number_input("Coefficient de soudure", value=1.0, min_value=0.1, max_value=1.0, step=0.05, key="hem_E")

    # Vérification des conditions pour le fond hémisphérique
    st.markdown("### Vérification des conditions d'application")

    # Condition 1: t ≤ 0.356 * L
    condition1 = t_s <= 0.356 * L
    st.markdown(f"**Condition 1 :** t ≤ 0.356 × L")
    st.latex(rf"{t_s:.2f} \leq 0.356 \times {L:.2f} = {0.356 * L:.2f}")
    if condition1:
        st.success("Condition 1 vérifiée")
    else:
        st.error("Condition 1 non vérifiée")

    # Condition 2: P < 0.665 * S * E
    condition2 = P < 0.665 * S * E
    max_pressure = 0.665 * S * E
    st.markdown(f"**Condition 2 :** P < 0.665 × S × E")
    st.latex(rf"{P:.2f} < 0.665 \times {S:.2f} \times {E:.2f} = {max_pressure:.2f}")
    if condition2:
        st.success("Condition 2 vérifiée")
    else:
        st.error("Condition 2 non vérifiée")

    # Calcul de l'épaisseur minimale face concave
    if condition1 and condition2:
        t_min_concave = (P * L) / (2 * S * E - 0.2 * P)
        st.success(f"Toutes les conditions sont vérifiées")
        st.success(f"**Épaisseur minimale face concave : t_min = {t_min_concave:.2f} mm**")
        conditions_verified = True
    else:
        st.error("Les conditions ne sont pas toutes vérifiées. Utilisez une méthode alternative ou modifiez les paramètres.")
        # Calcul alternatif si conditions non vérifiées
        t_min_concave = (P * L) / (2 * S * E - 0.2 * P)
        st.warning(f"Épaisseur calculée (conditions non vérifiées) : t_min = {t_min_concave:.2f} mm")
        conditions_verified = False

    # Séparateur visuel
    st.markdown("---")

    # ÉTAPE 2: CALCUL FACE CONVEXE
    st.markdown("## ÉTAPE 2 : Calcul sous pression sur la face convexe")

    # Paramètres supplémentaires pour la face convexe
    st.markdown("### Paramètres d'entrée")
    col_conv1, col_conv2 = st.columns(2)

    with col_conv1:
        P_ext = st.number_input("Pression externe (MPa)", value=1.0, min_value=0.01, max_value=50.0, key="hem_P_ext")
        L_ext = st.number_input("Rayon extérieur du fond hémisphérique (mm)", value=510.0, min_value=100.0, max_value=5000.0, key="hem_L_ext")

    with col_conv2:
        st.markdown("**Valeurs utilisées de l'étape 1:**")
        st.markdown(f"- Contrainte admissible : {S:.0f} MPa")
        st.markdown(f"- Épaisseur calculée : {t_min_concave:.2f} mm")
        st.markdown(f"- Coefficient E : 1")

    # CALCUL t (UG-33(c))
    st.markdown("### Calcul de l'épaisseur t (UG-33(c))")

    # Utilisation de l'épaisseur calculée de la face concave
    t_utilise = t_min_concave
    st.markdown(f"**Épaisseur utilisée :** t = {t_utilise:.2f} mm (de l'étape 1)")

    # Calcul du facteur A
    A = 0.125 / (L_ext / t_utilise)
    st.markdown(f"**Facteur A :** A = 0.125 / (L_ext/t) = 0.125 / ({L_ext:.2f}/{t_utilise:.2f}) = **{A:.4f}**")

    # Choix de la courbe
    st.markdown("### Détermination de la pression admissible")
    option = st.radio("Position du point A sur la courbe matériau/température :",
                      ("A est dans l'intervalle des courbes",
                       "A dépasse la courbe (à droite)",
                       "A est en dessous de la courbe (à gauche)"),
                      key="hem_courbe_option")

    # Initialisation de Pa et t final
    Pa = 0.0
    t_final = t_utilise

    if option == "A est dans l'intervalle des courbes":
        B = st.number_input("Valeur de B extraite de la courbe subpart 3 du code ASME division 2 (MPa)",
                           value=1.0, min_value=0.01, key="hem_B_value_1")
        Pa = B / (L_ext / t_utilise)
        st.success(f"Pression admissible Pa : {Pa:.2f} MPa")

        if Pa >= P_ext:
            t_final = t_utilise
            st.success(f"Épaisseur t suffisante : {t_final:.2f} mm")
        else:
            t_temp = t_utilise
            while Pa < P_ext:
                t_temp += 1
                Pa = B / (L_ext / t_temp)
            t_final = t_temp
            st.warning(f"Épaisseur t ajustée : {t_final:.2f} mm")

    elif option == "A dépasse la courbe (à droite)":
        st.info("Prolongement horizontal de l'extrémité supérieure de la courbe")
        B = st.number_input("Valeur de B extraite de la courbe subpart 3 du code ASME division 2 (dernier point de la courbe) (MPa)",
                           value=1.0, min_value=0.01, key="hem_B_value_2")
        Pa = B / (L_ext / t_utilise)
        st.success(f"Pression admissible Pa : {Pa:.2f} MPa")

        if Pa >= P_ext:
            t_final = t_utilise
            st.success(f"Épaisseur t suffisante : {t_final:.2f} mm")
        else:
            t_temp = t_utilise
            while Pa < P_ext:
                t_temp += 1
                Pa = B / (L_ext / t_temp)
            t_final = t_temp
            st.warning(f"Épaisseur t ajustée : {t_final:.2f} mm")

    else:  # "A est en dessous de la courbe (à gauche)"
        t_temp = t_utilise
        while True:
            Pa = 0.0625 * S * E / (L_ext / t_temp) ** 2
            if Pa >= P_ext:
                t_final = t_temp
                break
            else:
                t_temp += 1

        st.success(f"Pression admissible Pa : {Pa:.2f} MPa")
        if t_final > t_utilise:
            st.warning(f"Épaisseur t ajustée : {t_final:.2f} mm")
        else:
            st.success(f"Épaisseur t suffisante : {t_final:.2f} mm")

    # CALCUL DE L'ÉPAISSEUR FACE CONVEXE
    t_min_convexe = t_final
    st.markdown(f"### Épaisseur minimale face convexe :")
    st.latex(r"t_{\text{convexe}} = t = " + f"{t_final:.2f}\\ \\mathrm{{mm}}")

    # RÉSULTAT FINAL
    st.markdown("## RÉSULTAT FINAL")
    t_min_final = max(t_min_concave, t_min_convexe)

    col_res1, col_res2, col_res3 = st.columns(3)
    with col_res1:
        st.metric("Épaisseur face concave", f"{t_min_concave:.2f} mm")
        if not conditions_verified:
            st.caption("Conditions non vérifiées")
    with col_res2:
        st.metric("Épaisseur face convexe", f"{t_min_convexe:.2f} mm")
        st.caption(f"t: {t_final:.2f} mm")
    with col_res3:
        st.metric("ÉPAISSEUR MINIMALE FINALE", f"{t_min_final:.2f} mm")

    st.markdown(f"### Calcul de l'épaisseur minimale finale :")
    st.latex(r"t_{\text{min final}} = \max(t_{\text{concave}},\ t_{\text{convexe}}) = " +
             f"\\max({t_min_concave:.2f},\\ {t_min_convexe:.2f}) = {t_min_final:.2f}\\ \\mathrm{{mm}}")

    # Recommandations
    if not conditions_verified:
        st.warning("**Attention :** Les conditions d'application pour la face concave ne sont pas toutes vérifiées. Considérez :")
        if not condition1:
            st.markdown("- Réduire l'épaisseur nominale ou augmenter le rayon")
        if not condition2:
            st.markdown("- Réduire la pression de calcul ou augmenter la contrainte admissible")

    # Recommandations
    if not conditions_verified:
        st.warning("**Attention :** Les conditions d'application pour la face concave ne sont pas toutes vérifiées. Considérez :")
        if not condition1:
            st.markdown("- Réduire l'épaisseur nominale ou augmenter le rayon")
        if not condition2:
            st.markdown("- Réduire la pression de calcul ou augmenter la contrainte admissible")

    # SAUVEGARDE TEMPORAIRE (SANS AJOUTER AU PROJET)
    st.session_state['fond_hémisphérique_results_temp'] = {
        'P': P,
        'P_ext': P_ext,
        'L': L,
        'L_ext': L_ext,
        'S': S,
        'E': E,
        't_s': t_s,
        't_min_concave': t_min_concave,
        't_final': t_final,
        't_min_convexe': t_min_convexe,
        't_min_final': t_min_final,
        'Pa': Pa,
        'conditions_verified': conditions_verified,
        'verification_ok': Pa >= P_ext
    }

    # BOUTON DE VALIDATION POUR SAUVEGARDER
    st.markdown("---")
    st.markdown("### ✅ Validation du calcul")
    
    # Affichage du statut de vérification des conditions AVANT validation
    if conditions_verified:
        st.success("✅ Toutes les conditions ASME vérifiées")
    else:
        st.warning("⚠️ Certaines conditions ASME non vérifiées")
    
    if st.button("🔒 VALIDER ET SAUVEGARDER CE CALCUL", 
                 use_container_width=True, 
                 type="primary",
                 key="validate_hémisphérique"):
        
        # Sauvegarder définitivement
        st.session_state['fond_hémisphérique_results'] = st.session_state['fond_hémisphérique_results_temp']
        
        fond_name = st.session_state.get('stored_fond_name', f'Fond_Hémisphérique_{datetime.now().strftime("%H%M%S")}')
        fond_type = st.session_state.get('stored_fond_type', 'Fond hémisphérique')
        
        fond_data = {
            'name': fond_name,
            'type': fond_type,
            'results': st.session_state['fond_hémisphérique_results'],
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        # Ajouter au projet
        if 'project_fonds' not in st.session_state:
            st.session_state.project_fonds = []
        st.session_state.project_fonds.append(fond_data)
        
        st.success(f"✅ **Calcul validé et sauvegardé !** Fond '{fond_name}' ajouté au projet")
        st.info(f" Votre projet contient maintenant {len(st.session_state.project_fonds)} fond(s)")
        
        # Messages spécifiques selon la vérification des conditions
        if conditions_verified:
            st.success(" **Calcul conforme** - Toutes les conditions ASME respectées")
        else:
            st.warning(" **Calcul sous réserve** - Conditions ASME partiellement vérifiées")
        
        
    
    else:
        st.info("ℹ️ **Calcul en cours...** Modifiez les paramètres si nécessaire, puis cliquez sur 'VALIDER' pour sauvegarder")
        if not conditions_verified:
            st.warning("⚠️ **Attention :** Ce calcul sera sauvegardé avec des conditions non vérifiées")




def fond_plat_calculation():
    """Calcul de fond plat selon ASME UG-34 - VERSION COMPLÈTE"""
    
    st.markdown("""
    <div class="component-card">
        <h2>Dimensionnement de Fond Plat</h2>
        <p><strong>Application :</strong> Dimensionnement des fonds plats circulaires et non circulaires avec ou sans boulons</p>
        <p><strong>Méthodologie :</strong> Calcul selon UG-34 avec conditions de service et de serrage</p>
    </div>
    """, unsafe_allow_html=True)

    # CHOIX DE LA CONFIGURATION
    st.markdown("## Configuration du fond plat")

    col_config1, col_config2 = st.columns(2)

    with col_config1:
        forme_fond = st.selectbox(
            "Forme du fond plat :",
            ["Circulaire", "Non circulaire"],
            key="plat_forme_fond"
        )

    with col_config2:
        type_fixation = st.selectbox(
            "Type de fixation :",
            ["Sans boulons", "Avec boulons"],
            key="plat_type_fixation"
        )

    # Configuration sélectionnée
    config = f"{forme_fond} {type_fixation.lower()}"
    st.info(f"**Configuration sélectionnée :** Fond plat {config}")

    # PARAMÈTRES COMMUNS
    st.markdown("## Paramètres d'entrée")

    col_param1, col_param2, col_param3 = st.columns(3)

    with col_param1:
        P = st.number_input("Pression interne de calcul (MPa)",
                           value=0.1, min_value=0.0001, max_value=500000.0, key="plat_P")
        d = st.number_input("Diamètre d (mm) - voir FIG UG-34 page 34",
                           value=1.0, min_value=1.0, max_value=50000.0, key="plat_d")
        S_service = st.number_input("Contrainte admissible S à température de service (MPa)",
                                   value=1.0, min_value=1.0, max_value=50000.0, key="plat_S_service")

    with col_param2:
        E = st.number_input("Efficacité du joint E (tableau UW-12 pages 111 et 112)",
                           value=1.0, min_value=0.1, max_value=10000.0, key="plat_E")
        C = st.number_input("Facteur C (FIG UG-34 page 34 et UG-34(d) pages 35,36)",
                           value=0.1, min_value=0.1, max_value=10000.0, key="plat_C")

        if forme_fond == "Non circulaire":
            D_total = st.number_input("Diamètre total D pour calcul Z (mm)",
                                     value=1.0, min_value=1.0, max_value=60000.0, key="plat_D_total")
            L_perimetre = st.number_input("Périmètre L (mm) - pour boulons uniquement",
                                         value=1.0, min_value=1.0, max_value=200000.0, key="plat_L_perimetre")

    with col_param3:
        if type_fixation == "Avec boulons":
            C_boulons = st.number_input("Diamètre cercle boulonnage C (mm)",
                                       value=1.0, min_value=1.0, max_value=50000.0, key="plat_C_boulons")
            G = st.number_input("Diamètre moyen face contact joint G (mm)",
                               value=1.0, min_value=1.0, max_value=50000.0, key="plat_G")
            Ab = st.number_input("Aire section boulons Ab (mm²)",
                                value=1.0, min_value=1.0, max_value=50000.0, key="plat_Ab")

    # PARAMÈTRES SUPPLÉMENTAIRES POUR BOULONS
    if type_fixation == "Avec boulons":
        st.markdown("### Paramètres du joint et des boulons")

        col_joint1, col_joint2, col_joint3 = st.columns(3)

        with col_joint1:
            bo = st.number_input("Largeur siège joint bo (mm) - tableau 2-5-2 page 357",
                                value=0.0, min_value=0.0, max_value=2000.0, key="plat_bo")
            m = st.number_input("Facteur joint m - tableau 2-5.1 page 355,356",
                               value=0.0, min_value=0.0, max_value=6000.5, key="plat_m")
            y = st.number_input("Charge unitaire y (MPa) - tableau 2-5.1 page 355,356",
                               value=0.0, min_value=0.0, max_value=20000.0, key="plat_y")

        with col_joint2:
            Sb = st.number_input("Contrainte admissible boulons Sb (température calcul) (MPa)",
                                value=1.0, min_value=1.0, max_value=80000.0, key="plat_Sb")
            Sa = st.number_input("Contrainte admissible boulons Sa (température ambiante) (MPa)",
                                value=1.0, min_value=1.0, max_value=80000.0, key="plat_Sa")

        with col_joint3:
            # Calcul automatique de certains paramètres
            if bo <= 6.0:
                b = bo
                G_calc = G
                st.success(f"bo ≤ 6mm → b = bo = {b:.1f} mm")
                st.success(f"G = diamètre moyen = {G_calc:.0f} mm")
            else:
                Cb = 2.5
                b = Cb * (bo ** 0.5)
                G_calc = st.number_input("Diamètre extérieur face contact joint (mm)",
                                        value=1080.0, min_value=100.0, max_value=5000.0, step=10.0, key="plat_G_calc")
                st.warning(f"bo > 6mm → b = {Cb}√bo = {b:.2f} mm")
                st.warning(f"G = diamètre extérieur = {G_calc:.0f} mm")

        # Calcul du bras de levier
        hg = (C_boulons - G_calc) / 2
        st.markdown(f"**Bras de levier :** hg = (C - G)/2 = ({C_boulons:.0f} - {G_calc:.0f})/2 = **{hg:.1f} mm**")

    # CALCULS SELON LA CONFIGURATION
    st.markdown("## Calculs de dimensionnement")

    if forme_fond == "Circulaire" and type_fixation == "Sans boulons":
        # FOND PLAT CIRCULAIRE SANS BOULONS
        st.markdown("### Fond plat circulaire sans boulons")

        t_min = d * (C * P / (S_service * E)) ** 0.5

        st.markdown("**Formule utilisée :**")
        st.latex(r"t = d \cdot \sqrt{\frac{C \cdot P}{S \cdot E}}")

        st.success(f"**Épaisseur minimale requise : {t_min:.2f} mm**")

        # Sauvegarde des résultats
        config_plat = config
        P_plat = P
        d_plat = d
        S_service_plat = S_service
        E_plat = E
        C_plat = C
        t_min_plat = t_min

    elif forme_fond == "Circulaire" and type_fixation == "Avec boulons":
        # FOND PLAT CIRCULAIRE AVEC BOULONS
        st.markdown("### Fond plat circulaire avec boulons")

        # Calcul de Wm1
        Wm1 = 0.785 * (G_calc ** 2) * P + (2 * b * 3.14159 * G_calc * m * P)

        # Épaisseur condition de service
        terme1 = (S_service * E) / (C * P)
        terme2 = (1.9 * Wm1 * hg) / (S_service * E * (d ** 3))
        t_service = d * (terme1 + terme2) ** 0.5

        # Calcul de Wm2
        Wm2 = 3.14159 * b * G_calc * y

        # Calcul des aires requises
        Am1 = Wm1 / Sb
        Am2 = Wm2 / Sa
        Am = max(Am1, Am2)

        # Charge de serrage
        W_serrage = ((Am + Ab) * Sa) / 2

        # Épaisseur condition de serrage (P = 0)
        t_serrage = d * (1.9 * W_serrage * hg / (S_service * E * (d ** 3))) ** 0.5

        # RÉSULTAT FINAL
        t_min = max(t_service, t_serrage)

        st.markdown("#### Résultat final")
        col_res1, col_res2, col_res3 = st.columns(3)

        with col_res1:
            st.metric("ÉPAISSEUR condition de service", f"{t_service:.2f} mm")
        with col_res2:
            st.metric("ÉPAISSEUR condition de serrage du joint", f"{t_serrage:.2f} mm")
        with col_res3:
            st.metric("**ÉPAISSEUR FINALE**", f"{t_min:.2f} mm")

        st.latex(rf"t_{{min}} = \max({t_service:.2f}, {t_serrage:.2f}) = {t_min:.2f} \text{{ mm}}")

        # Variables pour sauvegarde
        config_plat = config
        P_plat = P
        d_plat = d
        S_service_plat = S_service
        E_plat = E
        C_plat = C
        t_min_plat = t_min

    elif forme_fond == "Non circulaire" and type_fixation == "Sans boulons":
        # FOND PLAT NON CIRCULAIRE SANS BOULONS
        st.markdown("### Fond plat non circulaire sans boulons")

        # Calcul du facteur Z
        Z = 3.4 - (2.4 * d / D_total)

        # Épaisseur minimale
        t_min = d * (Z * C * P / (S_service * E)) ** 0.5

        st.markdown("**Formule utilisée :**")
        st.latex(r"t = d \cdot \sqrt{\frac{Z \cdot C \cdot P}{S \cdot E}}")
        st.markdown(f"**Facteur Z :** {Z:.3f}")
        st.success(f"**Épaisseur minimale requise : {t_min:.2f} mm**")

        # Variables pour sauvegarde
        config_plat = config
        P_plat = P
        d_plat = d
        S_service_plat = S_service
        E_plat = E
        C_plat = C
        t_min_plat = t_min

    else:  # forme_fond == "Non circulaire" and type_fixation == "Avec boulons"
        # FOND PLAT NON CIRCULAIRE AVEC BOULONS
        st.markdown("### Fond plat non circulaire avec boulons")
        
        # Calcul du facteur Z
        Z = 3.4 - (2.4 * d / D_total)

        # Calcul de Wm1
        Wm1 = 0.785 * (G_calc ** 2) * P + (2 * b * 3.14159 * G_calc * m * P)

        # Épaisseur condition de service
        terme1 = (Z * C * P) / (S_service * E)
        terme2 = (6 * Wm1 * hg) / (S_service * E * L_perimetre * (d ** 2))
        t_service = d * (terme1 + terme2) ** 0.5

        # CONDITIONS DE SERRAGE
        # Calcul de Wm2
        Wm2 = 3.14159 * b * G_calc * y
        # Calcul des aires requises
        Am1 = Wm1 / Sb
        Am2 = Wm2 / Sa
        Am = max(Am1, Am2)

        # Charge de serrage
        W_serrage = ((Am + Ab) * Sa) / 2
        # Épaisseur condition de serrage (P = 0)
        t_serrage = d * (6 * W_serrage * hg / (S_service * E * L_perimetre * (d ** 2))) ** 0.5

        # RÉSULTAT FINAL
        t_min = max(t_service, t_serrage)

        st.markdown("#### Résultat final")
        col_res1, col_res2, col_res3 = st.columns(3)

        with col_res1:
            st.metric("ÉPAISSEUR condition de service du joint", f"{t_service:.2f} mm")
        with col_res2:
            st.metric("ÉPAISSEUR condition de serrage", f"{t_serrage:.2f} mm")
        with col_res3:
            st.metric("**ÉPAISSEUR FINALE**", f"{t_min:.2f} mm")

        st.latex(rf"t_{{min}} = \max({t_service:.2f}, {t_serrage:.2f}) = {t_min:.2f} \text{{ mm}}")

        # Variables pour sauvegarde
        config_plat = config
        P_plat = P
        d_plat = d
        S_service_plat = S_service
        E_plat = E
        C_plat = C
        t_min_plat = t_min

    # Tableau récapitulatif
    st.markdown("## Récapitulatif des résultats")

    recap_data = {
        "Paramètre": ["Configuration", "Pression (MPa)", "Diamètre d (mm)", "Facteur C"],
        "Valeur": [config, f"{P:.2f}", f"{d:.0f}", f"{C:.2f}"]
    }

    if forme_fond == "Non circulaire":
        Z = 3.4 - (2.4 * d / D_total)
        recap_data["Paramètre"].extend(["Facteur Z", "Diamètre D (mm)"])
        recap_data["Valeur"].extend([f"{Z:.3f}", f"{D_total:.0f}"])

    if type_fixation == "Avec boulons":
        recap_data["Paramètre"].extend(
            ["Bras levier hg (mm)", "Épaisseur service (mm)", "Épaisseur serrage (mm)"])
        recap_data["Valeur"].extend([f"{hg:.1f}", f"{t_service:.2f}", f"{t_serrage:.2f}"])

    recap_data["Paramètre"].append("**ÉPAISSEUR FINALE (mm)**")
    recap_data["Valeur"].append(f"**{t_min:.2f}**")

    import pandas as pd # type: ignore
    df_recap = pd.DataFrame(recap_data)
    st.table(df_recap)

    # SAUVEGARDE TEMPORAIRE (SANS AJOUTER AU PROJET)
    st.session_state['fond_plat_results_temp'] = {
        'config': config,
        'P': P,
        'd': d,
        'S': S_service,
        'E': E,
        'C': C,
        't_min_final': t_min
    }

    # BOUTON DE VALIDATION POUR SAUVEGARDER
    st.markdown("---")
    st.markdown("### ✅ Validation du calcul")
    
    # Information sur la configuration
    st.info(f"📐 **Configuration :** {config}")
    
    if not forme_fond == "Circulaire" or not type_fixation == "Sans boulons":
        st.info("ℹ️ **Note :** Calcul complet disponible pour cette configuration")
    
    if st.button("🔒 VALIDER ET SAUVEGARDER CE CALCUL", 
                 use_container_width=True, 
                 type="primary",
                 key="validate_plat"):
        
        # Sauvegarder définitivement
        st.session_state['fond_plat_results'] = st.session_state['fond_plat_results_temp']
        
        fond_name = st.session_state.get('stored_fond_name', f'Fond_Plat_{datetime.now().strftime("%H%M%S")}')
        fond_type = st.session_state.get('stored_fond_type', 'Fond plat')
        
        fond_data = {
            'name': fond_name,
            'type': fond_type,
            'results': st.session_state['fond_plat_results'],
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        # Ajouter au projet
        if 'project_fonds' not in st.session_state:
            st.session_state.project_fonds = []
        st.session_state.project_fonds.append(fond_data)
        
        st.success(f"✅ **Calcul validé et sauvegardé !** Fond '{fond_name}' ajouté au projet")
        st.info(f" Votre projet contient maintenant {len(st.session_state.project_fonds)} fond(s)")
        st.success(f" **Configuration validée :** {config}")
        
        
    
    else:
        st.info("ℹ️ **Calcul en cours...** Modifiez les paramètres si nécessaire, puis cliquez sur 'VALIDER' pour sauvegarder")

# ================================
# INTERFACES DE CALCUL PRINCIPALES
# ================================

def virole_calculation_interface():
    """Interface de calcul pour une virole spécifique"""
    virole_name = st.session_state.get('stored_virole_name', 'Virole')
    virole_type = st.session_state.get('stored_virole_type', 'Virole Cylindrique')
    
    st.markdown(f"""
    <div class="step-header">
        <h2>Calcul : {virole_name}</h2>
        <p><strong>Type :</strong> {virole_type}</p>
    </div>
    """, unsafe_allow_html=True)
    
    if virole_type == "Virole Cylindrique":
        st.markdown("**Calculs selon ASME Section VIII Div.1 - UG-27 (interne) et UG-28 (externe)**")
        
        st.markdown("### 1️⃣ Calcul sous Pression Interne")
        virole_internal_pressure_calculation()
        
        if 'virole_results' in st.session_state:
            st.markdown("### 2️⃣ Calcul sous Pression Externe")
            virole_external_pressure_stepwise()
            
            if st.session_state.get('external_results', {}).get('final_verification_complete', False):
                show_virole_completion_options()
        
    elif virole_type == "Virole Conique":
        st.markdown("**Calculs selon ASME Section VIII Div.1 - UG-32(e)**")
        
        st.markdown("### 1️⃣ Calcul sous Pression Interne")
        virole_conique_internal_pressure()
        
        if 'conique_results' in st.session_state:
            st.markdown("### 2️⃣ Calcul sous Pression Externe")
            virole_conique_external_pressure()
            
            if st.session_state.get('conique_ext_results', {}).get('final_verification_complete', False):
                show_virole_completion_options()

def tube_calculation_interface():
    """Interface de calcul pour un tube spécifique"""
    tube_name = st.session_state.get('stored_tube_name', 'Tube')
    tube_count = st.session_state.get('stored_tube_count', 1)
    
    st.markdown(f"""
    <div class="step-header">
        <h2>Calcul : {tube_name}</h2>
        <p><strong>Nombre de tubes :</strong> {tube_count}</p>
        <p><strong>Note :</strong> Calcul basé sur ASME UG-27 (identique aux viroles cylindriques)</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("**Calculs selon ASME Section VIII Div.1 - UG-27 (interne) et UG-28 (externe)**")
    
    st.markdown("### 1️⃣ Calcul sous Pression Interne")
    tube_internal_pressure_calculation()
    
    if 'tube_results' in st.session_state:
        st.markdown("### 2️⃣ Calcul sous Pression Externe")
        tube_external_pressure_stepwise()
        
        if st.session_state.get('tube_external_results', {}).get('final_verification_complete', False):
            show_tube_completion_options()

def fond_calculation_interface():
    """Interface de calcul pour un fond spécifique"""
    fond_name = st.session_state.get('stored_fond_name', 'Fond')
    fond_type = st.session_state.get('stored_fond_type', 'Fond elliptique')
    
    st.markdown(f"""
    <div class="step-header">
        <h2>Calcul : {fond_name}</h2>
        <p><strong>Type :</strong> {fond_type}</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Récupérer les dimensions sauvegardées si disponibles
    dimensions = st.session_state.get('stored_fond_dimensions', {})
    if dimensions:
        st.info(f"Dimensions détectées: Di={dimensions.get('Di', 'N/A')}mm, h={dimensions.get('h', 'N/A')}mm")
    
    # Appeler la fonction de calcul selon le type
    if fond_type == "Fond elliptique":
        fond_elliptique_calculation()
    elif fond_type == "Fond torisphérique":
        fond_torisphérique_calculation()
    elif fond_type == "Fond hémisphérique":
        fond_hémisphérique_calculation()
    elif fond_type == "Fond plat":
        fond_plat_calculation()
    else:
        st.error("Type de fond non reconnu")

# ================================
# FONCTIONS D'OPTIONS DE FIN DE CALCUL
# ================================
def plaque_calculation_interface():

    force_initialize_session_state()


    
       
    # Initialisation du type de plaque si pas encore défini
    if 'type_plaque_choisi' not in st.session_state:
        st.session_state.type_plaque_choisi = None
    
    # === SÉLECTION DU TYPE DE PLAQUE ===
    if st.session_state.type_plaque_choisi is None:
        st.markdown("##  Sélection du type de plaque tubulaire")
        
        st.markdown("""
        <div style="background-color: #f0f8ff; padding: 20px; border-radius: 10px; border-left: 5px solid #4CAF50;">
            <h3>Choisissez le type de plaque tubulaire à calculer :</h3>
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            ###  Plaque Tubulaire Fixe
            """)
            
            if st.button(" Calculer Plaque Fixe", 
                        key="btn_plaque_fixe",
                        use_container_width=True,
                        type="primary"):
                st.session_state.type_plaque_choisi = "fixe"
                st.session_state.etape_actuelle = 0  # Reset des étapes
                st.rerun()
        
        with col2:
            st.markdown("""
            ###  Plaque Tubulaire U-tube
            """)
            
            if st.button(" Calculer Plaque U-tube", 
                        key="btn_plaque_utube",
                        use_container_width=True,
                        type="secondary"):
                st.session_state.type_plaque_choisi = "utube"
                st.session_state.etape_actuelle = 0  # Reset des étapes
                st.rerun()
        
        return  # Arrêter ici jusqu'à ce qu'un choix soit fait
    
    # === AFFICHAGE DU TYPE CHOISI ===
    type_plaque = st.session_state.type_plaque_choisi
    
    if type_plaque == "fixe":
        type_display = "Plaque tubulaire fixe"
    else:
        type_display = "Plaque tubulaire U-tube"
    
    # Header avec type choisi et bouton de changement
    col1, col2 = st.columns([3, 1])
    
    with col1:
        st.markdown(f"""
        <div style="background-color: #e8f5e8; padding: 10px; border-radius: 5px; border-left: 4px solid #4CAF50;">
            <p><strong>Type sélectionné :</strong>  {type_display}</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        if st.button(" Changer type", key="btn_change_type"):
            st.session_state.type_plaque_choisi = None
            # Reset de toutes les données de session pour éviter les conflits
            keys_to_reset = [k for k in st.session_state.keys() if k.startswith(('etape_', 'donnees_etapes', 'coefficients_calcules', 'configuration_choisie'))]
            for key in keys_to_reset:
                del st.session_state[key]
            st.rerun()
    
    # === DÉLÉGATION VERS L'INTERFACE APPROPRIÉE ===
    if type_plaque == "fixe":
        # Appel de l'interface existante pour plaque fixe
        plaque_fixe_calculation_interface()
    elif type_plaque == "utube":
        # Appel de l'interface pour plaque U-tube (à implémenter)
        plaque_utube_calculation_interface()

    





def plaque_utube_calculation_interface():
    """Interface de calcul pour une plaque tubulaire U-tube"""
    plaque_name = st.session_state.get('stored_plaque_name', 'Plaque')
    
    st.markdown(f"""
    <div class="step-header">
        <h2>Calcul : {plaque_name}</h2>
        <p><strong>Type :</strong> Plaque tubulaire U-tube</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Permettre de modifier le nom - CLÉ UNIQUE POUR U-TUBE
    nouveau_nom = st.text_input(
        "Nom de la plaque",
        value=plaque_name,
        key="nom_plaque_utube"
    )
    
    if nouveau_nom != plaque_name:
        st.session_state.stored_plaque_name = nouveau_nom
    
    st.info("⚠️ **Important :** Ce calcul permet de vérifier l'épaisseur de la plaque tubulaire U-tube, pas de la calculer.")
    
    # Initialisation des variables de session pour les étapes U-TUBE
    if 'etape_actuelle_utube' not in st.session_state:
        st.session_state.etape_actuelle_utube = 0
    
    if 'configuration_choisie_utube' not in st.session_state:
        st.session_state.configuration_choisie_utube = None
    
    if 'donnees_etapes_utube' not in st.session_state:
        st.session_state.donnees_etapes_utube = {}
    
    if 'coefficients_calcules_utube' not in st.session_state:
        st.session_state.coefficients_calcules_utube = {}
    
    # Barre de progression - 12 étapes totales pour U-tube
    progress_value = (st.session_state.etape_actuelle_utube + 1) / 12
    st.progress(progress_value)
    
    if st.session_state.etape_actuelle_utube == 0:
        st.markdown("## Sélection de la Configuration U-tube")
        st.markdown("### Choisissez la configuration pour plaque tubulaire U-tube")
        
        # Sélection de la configuration avec les 6 options U-tube
        configuration = st.selectbox(
            "Sélectionnez votre configuration U-tube",
            [
                "", 
                "Configuration a", 
                "Configuration b", 
                "Configuration c", 
                "Configuration d", 
                "Configuration e", 
                "Configuration f"
            ],
            help="Référez-vous à la page 283 pour choisir la configuration adaptée à votre cas",
            key="config_selectbox_utube"
        )
        
        # Affichage des détails de la configuration sélectionnée
        if configuration and configuration != "":
            st.markdown(f"""
            <div style="background-color: #e8f5e8; padding: 12px; border-radius: 6px; border-left: 3px solid #4CAF50;">
                <p><strong>Configuration sélectionnée :</strong> {configuration}</p>
                <p><em>Spécifique aux contraintes des tubes en U</em></p>
            </div>
            """, unsafe_allow_html=True)
        
        # Bouton de confirmation
        if configuration and st.button(" Confirmer la configuration U-tube", key="btn_confirm_config_utube"):
            st.session_state.configuration_choisie_utube = configuration
            st.session_state.etape_actuelle_utube = 1
            st.success(f" {configuration} sélectionnée pour les tubes en U !")
            st.rerun()
    
    elif st.session_state.etape_actuelle_utube == 1:
        st.markdown("## Étape 1 : Paramètres Géométriques U-tube")
        st.markdown(f"**Configuration choisie :** {st.session_state.configuration_choisie_utube}")
        
        st.markdown("### Dimensions géométriques spécifiques aux tubes en U")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### Paramètres géométriques")
            r_o = st.number_input("Rayon jusqu'au centre du trou de tube le plus extérieur r₀ (mm)",
                                value=1332.5, min_value=1.0, max_value=250110.0,
                                help="Rayon jusqu'au centre du trou le plus extérieur",
                                key="r_o_utube")
            
            d = st.number_input("Diamètre du trou pour le tube d (mm)",
                                value=30.0, min_value=1.0, max_value=100000.0,
                                help="Diamètre du trou de passage du tube",
                                key="d_utube")
            
            p = st.number_input("Pas des tubes p (mm)",
                                value=37.5, min_value=1.0, max_value=10050.0,
                                help="Distance entre centres de tubes adjacents",
                                key="p_utube")
            
            A_L = st.number_input("Surface totale des zones sans tubes A_L (mm²)",
                                value=0.0, min_value=0.0, max_value=1000000.0,
                                help="Surface des zones non tubées sur la plaque",
                                key="A_L_utube")
        
        with col2:
            st.markdown("#### Propriétés matériau et géométrie")
            E = st.number_input("Module d'élasticité plaque E (MPa)",
                                value=185000.0, min_value=1.0, max_value=50000000.0,
                                help="À la température de calcul",
                                key="E_utube")
            
            h = st.number_input("Épaisseur plaque tubulaire h (mm)",
                                value=116.0, min_value=1.0, max_value=50000.0,
                                help="Épaisseur à vérifier",
                                key="h_utube")
            
            hg = st.number_input("Profondeur gorge cloison côté tubes hg (mm)",
                                value=0.0, min_value=0.0, max_value=10000.0,
                                help="Profondeur de la gorge de passage",
                                key="hg_utube")
            
            ct = st.number_input("Surépaisseur corrosion ct (mm)",
                                value=1.0, min_value=0.0, max_value=2000.0,
                                help="Surépaisseur pour la corrosion",
                                key="ct_utube")
        
        # Calculs
        if st.button(" Calculer les coefficients de l'étape 1", key="calc_step1_utube"):
            st.markdown("###  Résultats des calculs")
            
            # 1. Diamètre équivalent Do
            D_o = 2 * r_o + d
            st.write(f"**Dₒ** = 2 × r₀ + d = 2 × {r_o} + {d} = **{D_o:.1f} mm**")
            
            # 2. Efficacité ligament cisaillement μ
            mu = (p - d) / p
            st.write(f"**μ** = (p - d) / p = ({p} - {d}) / {p} = **{mu:.4f}**")
            
            # 3. Pas effectif p*
            terme_min = min(A_L, 4 * D_o * p)
            denominateur = (1 - (4 * terme_min) / (3.14159 * D_o ** 2)) ** 0.5
            p_star = p / denominateur
            st.write(f"**p*** = {p:.2f} / √[1 - (4 × min({A_L}, {4 * D_o * p:.0f})) / (π × {D_o}²)] = **{p_star:.2f} mm**")
            
            # 4. Efficacité ligament flexion μe
            mu_e = (p_star - d) / p_star
            st.write(f"**μₑ** = (p* - d) / p* = ({p_star:.2f} - {d}) / {p_star:.2f} = **{mu_e:.4f}**")
            
            # 5. Profondeur effective gorge
            h_prime_g = max((hg - ct), 0)
            st.write(f"**h'ₓ** = max(hg - ct, 0) = max({hg} - {ct}, 0) = **{h_prime_g:.1f} mm**")
            
            # Stockage des données U-tube
            st.session_state.donnees_etapes_utube[1] = {
                'r_o': r_o, 'd': d, 'p': p, 'A_L': A_L, 'E': E, 
                'h': h, 'hg': hg, 'ct': ct
            }
            
            st.session_state.coefficients_calcules_utube[1] = {
                'D_o': D_o, 'mu': mu, 'p_star': p_star, 
                'mu_e': mu_e, 'h_prime_g': h_prime_g
            }
            
            st.success("✅ Étape 1 terminée - Tous les coefficients géométriques U-tube calculés")
        
        # NAVIGATION SIMPLIFIÉE
        st.markdown("---")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("⬅ Retour Configuration", key="nav_back_1_utube"):
                st.session_state.etape_actuelle_utube = 0
                st.rerun()
        
        with col2:
            if 1 in st.session_state.coefficients_calcules_utube:
                if st.button("Étape 2 ➡", key="nav_next_1_utube"):
                    st.session_state.etape_actuelle_utube = 2
                    st.rerun()
            else:
                st.button("Étape 2 ➡", disabled=True, help="Complétez d'abord les calculs")
    
    elif st.session_state.etape_actuelle_utube == 2:
        st.markdown("## Étape 2 : Calcul des rapports de diamètres et moments MTS")
        st.markdown(f"**Configuration choisie :** {st.session_state.configuration_choisie_utube}")
        
        # Vérifier que l'étape 1 est complétée
        if 1 not in st.session_state.coefficients_calcules_utube:
            st.error(" Veuillez d'abord compléter l'étape 1 avant de continuer.")
            return
        
        # Récupérer D₀ de l'étape 1
        D_o = st.session_state.coefficients_calcules_utube[1]['D_o']
        st.info(f" **Dₒ** de l'étape 1 : {D_o:.1f} mm")
        
        # Fonction pour extraire la lettre de configuration
        def extraire_config(config_str):
            if config_str:
                config_lower = config_str.lower()
                if "configuration a" in config_lower:
                    return "a"
                elif "configuration b" in config_lower:
                    return "b"
                elif "configuration c" in config_lower:
                    return "c"
                elif "configuration d" in config_lower:
                    return "d"
                elif "configuration e" in config_lower:
                    return "e"
                elif "configuration f" in config_lower:
                    return "f"
            return "a"  # valeur par défaut
        
        config = extraire_config(st.session_state.configuration_choisie_utube)
        st.write(f" **Configuration détectée :** {config}")
        
        # Afficher les formules selon la configuration
        st.markdown("### Formules à utiliser pour cette configuration :")
        if config == "a":
            st.markdown("**Configuration a :**")
            st.latex(r"\rho_s = \frac{D_s}{D_0}")
            st.latex(r"\rho_c = \frac{D_c}{D_0}")
            
        elif config == "b":
            st.markdown("**Configuration b :**")
            st.latex(r"\rho_s = \frac{D_s}{D_0}")
            st.latex(r"\rho_c = \frac{G_c}{D_0}")
            
        elif config == "c":
            st.markdown("**Configuration c :**")
            st.latex(r"\rho_s = \frac{D_s}{D_0}")
            st.latex(r"\rho_c = \frac{G_c}{D_0}")
            
        elif config == "d":
            st.markdown("**Configuration d :**")
            st.latex(r"\rho_s = \frac{G_s}{D_0}")
            st.latex(r"\rho_c = \frac{G_c}{D_0}")
            
        elif config == "e":
            st.markdown("**Configuration e :**")
            st.latex(r"\rho_s = \frac{G_s}{D_0}")
            st.latex(r"\rho_c = \frac{D_c}{D_0}")
            
        elif config == "f":
            st.markdown("**Configuration f :**")
            st.latex(r"\rho_s = \frac{G_s}{D_0}")
            st.latex(r"\rho_c = \frac{D_c}{D_0}")
        
        st.markdown("### Paramètres nécessaires selon la configuration")
        
        # Initialiser toutes les variables à None pour éviter les erreurs
        Ds = None
        Dc = None
        Gs = None
        Gc = None
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### Paramètres côté tubes (pour ρs)")
            
            # Seulement les paramètres nécessaires pour ρs selon la configuration
            if config in ["a", "b", "c"]:
                # Pour configurations a, b, c : on a besoin de Ds
                Ds = st.number_input("Diamètre intérieur calandre côté tubes Ds (mm)",
                                    value=336.54, min_value=1.0, max_value=500000.0,
                                    help="Diamètre intérieur de la calandre côté tubes",
                                    key="Ds_utube_step2")
                st.write(f"ρs = Ds/D₀ = {Ds}/{D_o:.1f}")
                
            elif config in ["d", "e", "f"]:
                # Pour configurations d, e, f : on a besoin de Gs
                Gs = st.number_input("Diamètre moyen face contact joint côté tubes Gs (mm)",
                                    value=391.5, min_value=1.0, max_value=500000.0,
                                    help="Diamètre moyen de la face de contact du joint côté tubes",
                                    key="Gs_utube_step2")
                st.write(f"ρs = Gs/D₀ = {Gs}/{D_o:.1f}")
        
        with col2:
            st.markdown("#### Paramètres côté calandre (pour ρc)")
            
            # Seulement les paramètres nécessaires pour ρc selon la configuration
            if config in ["a", "e", "f"]:
                # Pour configurations a, e, f : on a besoin de Dc
                Dc = st.number_input("Diamètre intérieur virole  Dc (mm)",
                                    value=336.54, min_value=1.0, max_value=500000.0,
                                    help="Diamètre intérieur de la virole ",
                                    key="Dc_utube_step2")
                st.write(f"ρc = Dc/D₀ = {Dc}/{D_o:.1f}")
                
            elif config in ["b", "c", "d"]:
                # Pour configurations b, c, d : on a besoin de Gc
                Gc = st.number_input("Diamètre moyen face contact joint côté calandre Gc (mm)",
                                    value=391.5, min_value=1.0, max_value=500000.0,
                                    help="Diamètre moyen de la face de contact du joint côté calandre",
                                    key="Gc_utube_step2")
                st.write(f"ρc = Gc/D₀ = {Gc}/{D_o:.1f}")
        
        # Paramètres pour le calcul des moments MTS
        st.markdown("### Pressions pour le calcul des moments MTS")
        st.info(" **Les 3 cas de charges seront calculés automatiquement**")
        
        col1, col2 = st.columns(2)
        with col1:
            Pt = st.number_input("Pt - Pression côté tubes (MPa)",
                                value=1.0, min_value=0.0, max_value=100.0,
                                help="Pression utilisée pour Cas 1 et Cas 3",
                                key="Pt_utube_step2")
        with col2:
            Ps = st.number_input("Ps - Pression côté calandre (MPa)",
                                value=0.5, min_value=0.0, max_value=100.0,
                                help="Pression utilisée pour Cas 2 et Cas 3",
                                key="Ps_utube_step2")
        
        # Calcul des rapports ET des moments
        if st.button("Calculer les rapports de diamètres et moments MTS", key="calc_complete_utube"):
            st.markdown("###  Résultats des calculs")
            
            # Vérifier que les paramètres nécessaires sont définis
            try:
                # 1. CALCUL DES RAPPORTS selon la configuration
                st.markdown("####  Calcul des rapports de diamètres ρs et ρc")
                
                if config == "a":
                    if Ds is None or Dc is None:
                        st.error("Erreur : Ds et Dc doivent être définis pour la configuration a")
                        return
                    rho_s = Ds / D_o
                    rho_c = Dc / D_o
                    st.write(f" **ρs** = Ds/D₀ = {Ds}/{D_o:.1f} = **{rho_s:.4f}**")
                    st.write(f" **ρc** = Dc/D₀ = {Dc}/{D_o:.1f} = **{rho_c:.4f}**")
                    donnees_config = {'Ds': Ds, 'Dc': Dc}
                    
                elif config == "b":
                    if Ds is None or Gc is None:
                        st.error("Erreur : Ds et Gc doivent être définis pour la configuration b")
                        return
                    rho_s = Ds / D_o
                    rho_c = Gc / D_o
                    st.write(f" **ρs** = Ds/D₀ = {Ds}/{D_o:.1f} = **{rho_s:.4f}**")
                    st.write(f" **ρc** = Gc/D₀ = {Gc}/{D_o:.1f} = **{rho_c:.4f}**")
                    donnees_config = {'Ds': Ds, 'Gc': Gc}
                    
                elif config == "c":
                    if Ds is None or Gc is None:
                        st.error("Erreur : Ds et Gc doivent être définis pour la configuration c")
                        return
                    rho_s = Ds / D_o
                    rho_c = Gc / D_o
                    st.write(f" **ρs** = Ds/D₀ = {Ds}/{D_o:.1f} = **{rho_s:.4f}**")
                    st.write(f" **ρc** = Gc/D₀ = {Gc}/{D_o:.1f} = **{rho_c:.4f}**")
                    donnees_config = {'Ds': Ds, 'Gc': Gc}
                    
                elif config == "d":
                    if Gs is None or Gc is None:
                        st.error("Erreur : Gs et Gc doivent être définis pour la configuration d")
                        return
                    rho_s = Gs / D_o
                    rho_c = Gc / D_o
                    st.write(f"**ρs** = Gs/D₀ = {Gs}/{D_o:.1f} = **{rho_s:.4f}**")
                    st.write(f"**ρc** = Gc/D₀ = {Gc}/{D_o:.1f} = **{rho_c:.4f}**")
                    donnees_config = {'Gs': Gs, 'Gc': Gc}
                    
                elif config == "e":
                    if Gs is None or Dc is None:
                        st.error("Erreur : Gs et Dc doivent être définis pour la configuration e")
                        return
                    rho_s = Gs / D_o
                    rho_c = Dc / D_o
                    st.write(f" **ρs** = Gs/D₀ = {Gs}/{D_o:.1f} = **{rho_s:.4f}**")
                    st.write(f" **ρc** = Dc/D₀ = {Dc}/{D_o:.1f} = **{rho_c:.4f}**")
                    donnees_config = {'Gs': Gs, 'Dc': Dc}
                    
                elif config == "f":
                    if Gs is None or Dc is None:
                        st.error("Erreur : Gs et Dc doivent être définis pour la configuration f")
                        return
                    rho_s = Gs / D_o
                    rho_c = Dc / D_o
                    st.write(f" **ρs** = Gs/D₀ = {Gs}/{D_o:.1f} = **{rho_s:.4f}**")
                    st.write(f" **ρc** = Dc/D₀ = {Dc}/{D_o:.1f} = **{rho_c:.4f}**")
                    donnees_config = {'Gs': Gs, 'Dc': Dc}
                
                # 2. CALCUL DES MOMENTS MTS pour les 3 cas de charges
                st.markdown("####  Calcul des moments MTS pour tous les cas")
                
                # Formule : MTS = (D₀²/16) × [(ρs - 1)(ρs² + 1)Ps - (ρc - 1)(ρc² + 1)Pt]
                
                resultats_cas = {}
                
                # CAS 1 : Pression côté tubes seulement (Pt ≠ 0, Ps = 0)
                MTS_cas1 = (D_o**2 / 16) * ((rho_s - 1) * (rho_s**2 + 1) * 0.0 - (rho_c - 1) * (rho_c**2 + 1) * Pt)
                resultats_cas['Cas 1'] = {
                    'Pt': Pt, 'Ps': 0.0, 'MTS': MTS_cas1,
                    'description': 'Pression côté tubes seulement'
                }
                
                # CAS 2 : Pression côté virole seulement (Ps ≠ 0, Pt = 0)
                MTS_cas2 = (D_o**2 / 16) * ((rho_s - 1) * (rho_s**2 + 1) * Ps - (rho_c - 1) * (rho_c**2 + 1) * 0.0)
                resultats_cas['Cas 2'] = {
                    'Pt': 0.0, 'Ps': Ps, 'MTS': MTS_cas2,
                    'description': 'Pression côté calandre seulement'
                }
                
                # CAS 3 : Pression des deux côtés (Pt ≠ 0, Ps ≠ 0)
                MTS_cas3 = (D_o**2 / 16) * ((rho_s - 1) * (rho_s**2 + 1) * Ps - (rho_c - 1) * (rho_c**2 + 1) * Pt)
                resultats_cas['Cas 3'] = {
                    'Pt': Pt, 'Ps': Ps, 'MTS': MTS_cas3,
                    'description': 'Pression des deux côtés'
                }
                
                # Affichage des résultats des moments
                st.markdown("####  Résumé des moments MTS")
                
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.markdown("** Cas 1**")
                    st.markdown("*Pression côté virole seulement*")
                    st.write(f"Pt = {Pt} MPa")
                    st.write(f"Ps = 0.0 MPa")
                    st.write(f"**MTS = {MTS_cas1:.2f} N⋅mm/mm**")
                
                with col2:
                    st.markdown("** Cas 2**")
                    st.markdown("*Pression côté calandre seulement*")
                    st.write(f"Pt = 0.0 MPa")
                    st.write(f"Ps = {Ps} MPa")
                    st.write(f"**MTS = {MTS_cas2:.2f} N⋅mm/mm**")
                
                with col3:
                    st.markdown("** Cas 3**")
                    st.markdown("*Pression des deux côtés*")
                    st.write(f"Pt = {Pt} MPa")
                    st.write(f"Ps = {Ps} MPa")
                    st.write(f"**MTS = {MTS_cas3:.2f} N⋅mm/mm**")
                
                # Stockage des données
                donnees_step2 = {
                    'D_o': D_o,
                    'rho_s': rho_s,
                    'rho_c': rho_c,
                    'Pt': Pt,
                    'Ps': Ps,
                    'resultats_cas': resultats_cas,
                    'configuration': config
                }
                donnees_step2.update(donnees_config)
                
                st.session_state.donnees_etapes_utube[2] = donnees_step2
                st.session_state.coefficients_calcules_utube[2] = {
                    'rho_s': rho_s,
                    'rho_c': rho_c,
                    'resultats_cas': resultats_cas
                }
                
                st.success(" Étape 2 terminée - Rapports de diamètres et moments MTS calculés pour tous les cas")
                
                with st.expander(" Détails des calculs et formules"):
                    st.markdown("### Paramètres utilisés")
                    st.write(f"- Configuration : {config}")
                    st.write(f"- D₀ = {D_o:.1f} mm (de l'étape 1)")
                    
                    for param, value in donnees_config.items():
                        st.write(f"- {param} = {value} mm")
                    
                    st.markdown("### Résultats des rapports")
                    st.write(f"- ρs = {rho_s:.4f}")
                    st.write(f"- ρc = {rho_c:.4f}")
                    
                    st.markdown("### Formule MTS")
                    st.latex(r"M_{TS} = \frac{D_0^2}{16} \times [(\rho_s - 1)(\rho_s^2 + 1)P_s - (\rho_c - 1)(\rho_c^2 + 1)P_t]")
                    
                    st.markdown("### Détail des calculs pour chaque cas")
                    for cas, data in resultats_cas.items():
                        st.markdown(f"**{cas} - {data['description']} :**")
                        st.write(f"Pt = {data['Pt']} MPa, Ps = {data['Ps']} MPa")
                        st.write(f"**MTS = {data['MTS']:.2f} N⋅mm/mm**")
                        st.markdown("---")
                    
            except Exception as e:
                st.error(f"Erreur lors du calcul : {str(e)}")
                st.error("Veuillez vérifier que tous les paramètres nécessaires sont saisis.")
        
      
        # NAVIGATION SIMPLIFIÉE
        st.markdown("---")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("⬅ Étape 1", key="nav_back_2_utube"):
                st.session_state.etape_actuelle_utube = 1
                st.rerun()
        
        with col2:
            if 2 in st.session_state.coefficients_calcules_utube:
                if st.button("Étape 3 ➡", key="nav_next_2_utube"):
                    st.session_state.etape_actuelle_utube = 3
                    st.rerun()
            else:
                st.button("Étape 3 ➡", disabled=True, help="Complétez d'abord les calculs")

    elif st.session_state.etape_actuelle_utube == 3:
        st.markdown("## Étape 3 : Calcul des coefficients E*/E et ν*")
        st.markdown(f"**Configuration choisie :** {st.session_state.configuration_choisie_utube}")
        
        # Vérifier que l'étape 2 est complétée
        if 2 not in st.session_state.coefficients_calcules_utube:
            st.error(" Veuillez d'abord compléter l'étape 2 avant de continuer.")
            return
        
        # Récupération des données des étapes précédentes
        donnees_etape1 = st.session_state.donnees_etapes_utube[1]
        coeffs_etape1 = st.session_state.coefficients_calcules_utube[1]
        donnees_etape2 = st.session_state.donnees_etapes_utube[2]
        
        # Récupération des paramètres nécessaires
        h = donnees_etape1['h']
        p = donnees_etape1['p']
        mu_e = coeffs_etape1['mu_e']  # μe pour les U-tubes
        config = donnees_etape2['configuration']
        
        st.info(f" **Paramètres récupérés :** h = {h} mm, p = {p} mm, μₑ = {mu_e:.4f}")
        
        st.markdown("### Paramètres de disposition des tubes")
        
        # Choix de la disposition
        disposition = st.radio(
            "Choisissez la disposition des tubes (voir FIG.UHX-12.2 page 280)",
            ["Disposition triangulaire équilatérale", "Disposition carrée"],
            help="Cette sélection influence les coefficients α et β utilisés",
            key="disposition_utube_step3"
        )
        
        if st.button("Calculer les coefficients E*/E et ν*", key="calc_step3_utube"):
            import math
        
            st.markdown("### Résultats des calculs")
            
            # 1. Calcul du rapport h/p
            h_sur_p = h / p
            st.write(f"**Rapport h/p** = {h}/{p} = **{h_sur_p:.4f}**")
            st.write(f"**μₑ** = {mu_e:.4f}")
            
            # 2. Définition des tableaux de coefficients selon UHX-11.5.2
            if disposition == "Disposition triangulaire équilatérale":
                coeffs_triangulaire = {
                    0.10: {'alpha': [0.0353, 1.2502, -0.0491, 0.3604, -0.6100],
                          'beta': [-0.0958, 0.6209, -0.8683, 2.1099, -1.6831]},
                    0.15: {'alpha': [0.0353, 1.2502, -0.0491, 0.3604, -0.6100],
                          'beta': [0.8897, -9.0855, 36.1435, -59.5425, 35.8223]},
                    0.25: {'alpha': [0.0135, 0.9910, 1.0080, -1.0498, 0.0184],
                          'beta': [0.7439, -4.4989, 12.5779, -14.2092, 5.7822]},
                    0.50: {'alpha': [0.0054, 0.5279, 3.0461, -4.3657, 1.9435],
                          'beta': [0.9100, -4.8901, 12.4325, -12.7039, 4.4298]},
                    1.00: {'alpha': [0.0054, 0.5279, 3.0461, -4.3657, 1.9435],
                          'beta': [0.9923, -4.8759, 12.3572, -13.7214, 5.7629]},
                    2.00: {'alpha': [-0.0029, 0.2126, 3.9906, -6.1730, 3.4307],
                          'beta': [0.9966, -4.1978, 9.0478, -7.9955, 2.2398]}
                }
                coeffs_table = coeffs_triangulaire
            else:
                coeffs_carre = {
                    0.10: {'alpha': [0.0676, 1.5756, -1.2119, 1.7715, -1.2628],
                          'beta': [0.0723, 0.8074, -0.5880, 0.8807, -0.6546]},
                    0.25: {'alpha': [0.0250, 1.9251, -3.5230, 6.9830, -5.0017],
                          'beta': [0.0405, 0.8263, -0.9702, 2.0486, -1.4728]},
                    0.50: {'alpha': [0.0394, 1.3024, -1.1041, 2.8714, -2.3994],
                          'beta': [0.0364, 0.6580, -0.4707, 1.2937, -1.0373]},
                    2.00: {'alpha': [0.0372, 1.0314, -0.6402, 2.6201, -2.1929],
                          'beta': [0.0298, 0.5307, -0.3003, 1.0244, -0.8593]}
                }
                coeffs_table = coeffs_carre
            
            # 3. Sélection des coefficients selon h/p
            if h_sur_p <= 0.10:
                coeffs_utilises = coeffs_table[0.10]
                h_p_utilise = 0.10
            elif h_sur_p <= 0.15 and disposition == "Disposition triangulaire équilatérale":
                coeffs_utilises = coeffs_table[0.15]
                h_p_utilise = 0.15
            elif h_sur_p <= 0.25:
                coeffs_utilises = coeffs_table[0.25]
                h_p_utilise = 0.25
            elif h_sur_p <= 0.50:
                coeffs_utilises = coeffs_table[0.50]
                h_p_utilise = 0.50
            elif h_sur_p <= 1.00 and disposition == "Disposition triangulaire équilatérale":
                coeffs_utilises = coeffs_table[1.00]
                h_p_utilise = 1.00
            else:  # h_sur_p >= 2.00
                coeffs_utilises = coeffs_table[2.00]
                h_p_utilise = 2.00
            
            st.write(f"**Tableau utilisé :** h/p = {h_p_utilise} ({disposition})")
            
            # Vérification de la validité de μe
            if 0.1 <= mu_e <= 0.6:
                # 4. Calcul de E*/E
                alphas = coeffs_utilises['alpha']
                E_star_sur_E = (alphas[0] +
                               alphas[1] * mu_e +
                               alphas[2] * mu_e ** 2 +
                               alphas[3] * mu_e ** 3 +
                               alphas[4] * mu_e ** 4)
                
                # 5. Calcul de ν*
                betas = coeffs_utilises['beta']
                nu_star = (betas[0] +
                          betas[1] * mu_e +
                          betas[2] * mu_e ** 2 +
                          betas[3] * mu_e ** 3 +
                          betas[4] * mu_e ** 4)
                
                st.markdown("#### Résultats principaux")
                st.write(f"E*/E = {E_star_sur_E:.4f}")
                st.write(f"ν* = {nu_star:.4f}")
                
                # Stockage des données
                donnees_step3 = {
                    'h_sur_p': h_sur_p,
                    'disposition': disposition,
                    'E_star_sur_E': E_star_sur_E,
                    'nu_star': nu_star
                }
                
                st.session_state.donnees_etapes_utube[3] = donnees_step3
                st.session_state.coefficients_calcules_utube[3] = {
                    'E_star_sur_E': E_star_sur_E,
                    'nu_star': nu_star
                }
                
                st.success(" Étape 3 terminée - Coefficients E*/E et ν* calculés")
            
            else:
                st.error(f" **Erreur :** μₑ = {mu_e:.4f} est hors de la plage valide [0.1, 0.6]")
        
        # NAVIGATION AVEC ROUTAGE SELON CONFIGURATION
        st.markdown("---")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("⬅ Étape 2", key="nav_back_3_utube"):
                st.session_state.etape_actuelle_utube = 2
                st.rerun()
        
        with col2:
            if 3 in st.session_state.coefficients_calcules_utube:
                # ROUTAGE SELON CONFIGURATION
                if config == "d":
                    if st.button("Étape 5 ➡", key="nav_next_3_utube"):
                        st.session_state.etape_actuelle_utube = 5
                        st.rerun()
                else:  # configurations a, b, c, e, f
                    if st.button("Étape 4 ➡", key="nav_next_3_utube"):
                        st.session_state.etape_actuelle_utube = 4
                        st.rerun()
            else:
                if config == "d":
                    st.button("Étape 5 ➡", disabled=True, help="Complétez d'abord les calculs")
                else:
                    st.button("Étape 4 ➡", disabled=True, help="Complétez d'abord les calculs")

        
         
    elif st.session_state.etape_actuelle_utube == 4:
        st.markdown("## Étape 4 : Calcul des coefficients de virole et calandre")
        st.markdown(f"**Configuration choisie :** {st.session_state.configuration_choisie_utube}")
        
        # Vérifier que l'étape 3 est complétée
        if 3 not in st.session_state.coefficients_calcules_utube:
            st.error(" Veuillez d'abord compléter l'étape 3 avant de continuer.")
            return
        
        # Récupération des données des étapes précédentes
        donnees_etape1 = st.session_state.donnees_etapes_utube[1]
        donnees_etape2 = st.session_state.donnees_etapes_utube[2]
        donnees_etape3 = st.session_state.donnees_etapes_utube[3]
        
        # Récupération des paramètres nécessaires
        h = donnees_etape1['h']
        config = donnees_etape2['configuration']
        
        # Extraction des diamètres selon la configuration
        if config in ["a", "b", "c"]:
            Ds = donnees_etape2['Ds']
        else:  # config in ["e", "f"]
            Gs = donnees_etape2['Gs']
        
        if config in ["a", "e", "f"]:
            Dc = donnees_etape2['Dc']
        else:  # config in ["b", "c"]  - ne devrait pas arriver à l'étape 4
            Gc = donnees_etape2['Gc']
        
        st.info(f" **Configuration :** {config} | **Épaisseur plaque :** h = {h} mm")
        
        # Selon la configuration, calculer les coefficients appropriés
        if config in ["a", "b", "c"]:
            st.markdown("###  Calcul des coefficients de calandre")
            st.markdown("**Configurations a, b, c : Calcul de βs, ks, λs, δs, et ωs**")
            
            # Affichage des formules
            st.markdown("#### Formules utilisées :")
            st.latex(r"\beta_s = \frac{\sqrt[4]{12(1-\nu_s^2)}}{\sqrt{(D_s + t_s)t_s}}")
            st.latex(r"k_s = \beta_s \frac{E_s t_s^3}{6(1-\nu_s^2)}")
            st.latex(r"\lambda_s = \frac{6 D_s}{h^3} k_s \left(1 + h\beta_s + \frac{h^2\beta_s^2}{2}\right)")
            st.latex(r"\delta_s = \frac{D_s^2}{4E_s t_s} \left(1 - \frac{\nu_s}{2}\right)")
            st.latex(r"\omega_s = \rho_s k_s \beta_s \delta_s \left(1 + h\beta_s\right)")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("#### Paramètres de la calandre")
                vs = st.number_input("Coefficient de Poisson calandre νs",
                                    value=0.3, min_value=0.0, max_value=0.5,
                                    help="Coefficient de Poisson de la calandre",
                                    key="vs_utube_step4")
                
                Es = st.number_input("Module de Young calandre Es (MPa)",
                                    value=185000.0, min_value=1.0, max_value=50000000.0,
                                    help="Module d'élasticité de la calandre à la température de calcul",
                                    key="Es_utube_step4")
            
            with col2:
                ts = st.number_input("Épaisseur nominale calandre ts (mm)",
                                    value=25.0, min_value=1.0, max_value=1000.0,
                                    help="Épaisseur nominale de la calandre",
                                    key="ts_utube_step4")
                
                st.write(f"**Ds utilisé :** {Ds} mm")
                st.write(f"**ρs :** {donnees_etape2['rho_s']:.4f}")
            
            if st.button(" Calculer les coefficients de calandre", key="calc_calendre_utube"):
                import math
                
                rho_s = donnees_etape2['rho_s']
                
                # Calculs des coefficients de virole
                # 1. βs
                beta_s = (12 * (1 - vs**2))**(1/4) / math.sqrt((Ds + ts) * ts)
                
                # 2. ks
                k_s = beta_s * (Es * ts**3) / (6 * (1 - vs**2))
                
                # 3. λs
                lambda_s = (6 * Ds / h**3) * k_s * (1 + h * beta_s + (h**2 * beta_s**2) / 2)
                
                # 4. δs
                delta_s = ((Ds**2) / (4 * Es * ts)) * (1 - vs/2)
                
                # 5. ωs
                omega_s = rho_s * k_s * beta_s * delta_s * (1 + h * beta_s)
                
                st.markdown("###  Résultats des coefficients de calandre")
                st.write(f" **βs** = {beta_s:.6f} mm⁻¹")
                st.write(f" **ks** = {k_s:.2f} N⋅mm")
                st.write(f" **λs** = {lambda_s:.6f}")
                st.write(f" **δs** = {delta_s:.6f} mm²/N")
                st.write(f" **ωs** = {omega_s:.6f}")
                
                # Stockage des résultats de calandre
                coeffs_calandre = {
                    'vs': vs, 'Es': Es, 'ts': ts,
                    'beta_s': beta_s, 'k_s': k_s, 'lambda_s': lambda_s,
                    'delta_s': delta_s, 'omega_s': omega_s
                }
                
                if 'coeffs_step4' not in st.session_state:
                    st.session_state.coeffs_step4 = {}
                st.session_state.coeffs_step4['calandre'] = coeffs_calandre
                
                st.success(" Coefficients de calandre calculés")
        
        if config in ["a", "e", "f"]:
            st.markdown("###  Calcul des coefficients de virole")
            st.markdown("**Configurations a, e, f : Calcul de βc, kc, λc, δc, et ωc**")
            
            # Affichage des formules
            st.markdown("#### Formules utilisées :")
            st.latex(r"\beta_c = \frac{\sqrt[4]{12(1-\nu_c^2)}}{\sqrt{(D_c + t_c)t_c}}")
            st.latex(r"k_c = \beta_c \frac{E_c t_c^3}{6(1-\nu_c^2)}")
            st.latex(r"\lambda_c = \frac{6 D_c}{h^3} k_c \left(1 + h\beta_c + \frac{h^2\beta_c^2}{2}\right)")
            st.latex(r"\delta_c = \frac{D_c^2}{4E_c t_c} \left(1 - \frac{\nu_c}{2}\right)")
            st.latex(r"\omega_c = \rho_c k_c \beta_c \delta_c \left(1 + h\beta_c\right)")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("#### Paramètres de la virole")
                vc = st.number_input("Coefficient de Poisson virole νc",
                                    value=0.3, min_value=0.0, max_value=0.5,
                                    help="Coefficient de Poisson de la virole",
                                    key="vc_utube_step4")
                
                Ec = st.number_input("Module de Young virole Ec (MPa)",
                                    value=185000.0, min_value=1.0, max_value=50000000.0,
                                    help="Module d'élasticité de la calandre à la température de calcul",
                                    key="Ec_utube_step4")
            
            with col2:
                tc = st.number_input("Épaisseur nominale virole tc (mm)",
                                    value=25.0, min_value=1.0, max_value=1000.0,
                                    help="Épaisseur nominale de la virole",
                                    key="tc_utube_step4")
                
                st.write(f"**Dc utilisé :** {Dc} mm")
                st.write(f"**ρc :** {donnees_etape2['rho_c']:.4f}")
            
            if st.button(" Calculer les coefficients de virole", key="calc_virole_utube"):
                import math
                
                rho_c = donnees_etape2['rho_c']
                
                # Calculs des coefficients de calandre
                # 1. βc
                beta_c = (12 * (1 - vc**2))**(1/4) / math.sqrt((Dc + tc) * tc)
                
                # 2. kc
                k_c = beta_c * (Ec * tc**3) / (6 * (1 - vc**2))
                
                # 3. λc
                lambda_c = (6 * Dc / h**3) * k_c * (1 + h * beta_c + (h**2 * beta_c**2) / 2)
                
                # 4. δc
                delta_c = ((Dc**2) / (4 * Ec * tc)) * (1 - vc/2)
                
                # 5. ωc
                omega_c = rho_c * k_c * beta_c * delta_c * (1 + h * beta_c)
                
                st.markdown("###  Résultats des coefficients de virole")
                st.write(f" **βc** = {beta_c:.6f} mm⁻¹")
                st.write(f" **kc** = {k_c:.2f} N⋅mm")
                st.write(f" **λc** = {lambda_c:.6f}")
                st.write(f" **δc** = {delta_c:.6f} mm²/N")
                st.write(f" **ωc** = {omega_c:.6f}")
                
                # Stockage des résultats de calandre
                coeffs_virole = {
                    'vc': vc, 'Ec': Ec, 'tc': tc,
                    'beta_c': beta_c, 'k_c': k_c, 'lambda_c': lambda_c,
                    'delta_c': delta_c, 'omega_c': omega_c
                }
                
                if 'coeffs_step4' not in st.session_state:
                    st.session_state.coeffs_step4 = {}
                st.session_state.coeffs_step4['virole'] = coeffs_virole
                
                st.success(" Coefficients de virole calculés")
        
        # Vérification que tous les coefficients nécessaires sont calculés
        coeffs_requis_ok = False
        if hasattr(st.session_state, 'coeffs_step4'):
            if config in ["a"]:
                # Configuration a : virole ET calandre
                coeffs_requis_ok = 'virole' in st.session_state.coeffs_step4 and 'calandre' in st.session_state.coeffs_step4
            elif config in ["b", "c"]:
                # Configurations b, c : calandre seulement
                coeffs_requis_ok = 'calandre' in st.session_state.coeffs_step4
            elif config in ["e", "f"]:
                # Configurations e, f : virole seulement
                coeffs_requis_ok = 'virole' in st.session_state.coeffs_step4
        
        if coeffs_requis_ok:
            # Stockage final des données de l'étape 4
            donnees_step4 = {
                'configuration': config,
                'coefficients_calcules': st.session_state.coeffs_step4
            }
            
            st.session_state.donnees_etapes_utube[4] = donnees_step4
            st.session_state.coefficients_calcules_utube[4] = st.session_state.coeffs_step4
            
            with st.expander(" Résumé de tous les coefficients calculés"):
                if 'calandre' in st.session_state.coeffs_step4:
                    st.markdown("### Coefficients de calandre")
                    calandre = st.session_state.coeffs_step4['calandre']
                    st.write(f"- βs = {calandre['beta_s']:.6f} mm⁻¹")
                    st.write(f"- ks = {calandre['k_s']:.2f} N⋅mm")
                    st.write(f"- λs = {calandre['lambda_s']:.6f}")
                    st.write(f"- δs = {calandre['delta_s']:.6f} mm²/N")
                    st.write(f"- ωs = {calandre['omega_s']:.6f}")
                
                if 'virole' in st.session_state.coeffs_step4:
                    st.markdown("### Coefficients de virole")
                    virole = st.session_state.coeffs_step4['virole']
                    st.write(f"- βc = {virole['beta_c']:.6f} mm⁻¹")
                    st.write(f"- kc = {virole['k_c']:.2f} N⋅mm")
                    st.write(f"- λc = {virole['lambda_c']:.6f}")
                    st.write(f"- δc = {virole['delta_c']:.6f} mm²/N")
                    st.write(f"- ωc = {virole['omega_c']:.6f}")
        
        # NAVIGATION SIMPLIFIÉE
        st.markdown("---")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("⬅ Étape 3", key="nav_back_4_utube"):
                st.session_state.etape_actuelle_utube = 3
                st.rerun()
        
        with col2:
            if coeffs_requis_ok:
                if st.button("Étape 5 ➡", key="nav_next_4_utube"):
                    st.session_state.etape_actuelle_utube = 5
                    st.rerun()
            else:
                etapes_requises = []
                if config in ["a", "b", "c"] and ('coeffs_step4' not in st.session_state or 'calandre' not in st.session_state.coeffs_step4):
                    etapes_requises.append("coefficients de calandre")
                if config in ["a", "e", "f"] and ('coeffs_step4' not in st.session_state or 'virole' not in st.session_state.coeffs_step4):
                    etapes_requises.append("coefficients de virole")
                
                message = f"Calculez d'abord : {', '.join(etapes_requises)}"
                st.button("Étape 5 ➡", disabled=True, help=message)


    elif st.session_state.etape_actuelle_utube == 5:
        st.markdown("## Étape 5 : Calcul du rapport de diamètre K et du coefficient F")
        st.markdown(f"**Configuration choisie :** {st.session_state.configuration_choisie_utube}")
        
        # Vérifier les étapes précédentes
        etapes_requises = [1, 2, 3]
        donnees_etape2 = st.session_state.donnees_etapes_utube[2]
        config = donnees_etape2['configuration']
        
        # Vérifier l'étape 4 si nécessaire selon la configuration
        if config != "d":
            etapes_requises.append(4)
        
        for etape in etapes_requises:
            if etape not in st.session_state.coefficients_calcules_utube:
                st.error(f" Veuillez d'abord compléter l'étape {etape} avant de continuer.")
                return
        
        # Récupération des données des étapes précédentes
        donnees_etape1 = st.session_state.donnees_etapes_utube[1]
        donnees_etape3 = st.session_state.donnees_etapes_utube[3]
        coeffs_etape1 = st.session_state.coefficients_calcules_utube[1]
        coeffs_etape3 = st.session_state.coefficients_calcules_utube[3]
        
        # Paramètres des étapes précédentes
        E_plaque = donnees_etape1['E']  # Module de Young de la plaque (étape 1)
        D_o = coeffs_etape1['D_o']  # Diamètre équivalent (étape 1)
        E_star_sur_E = coeffs_etape3['E_star_sur_E']  # Rapport E*/E (étape 3)
        nu_star = coeffs_etape3['nu_star']  # ν* (étape 3)
        
        # Calcul de E*
        E_star = E_plaque * E_star_sur_E
        
        st.info(f" **Paramètres récupérés :** E = {E_plaque} MPa, Dₒ = {D_o:.1f} mm, E*/E = {E_star_sur_E:.4f}, ν* = {nu_star:.4f}")
        st.write(f"**E* calculé :** {E_star:.0f} MPa")
        
        # Affichage des formules
        with st.expander(" Formules de l'étape 5"):
            st.latex(r"K = \frac{A}{D_o}")
            st.markdown("#### Coefficient F selon les configurations :")
            if config == "a":
                st.latex(r"F = \frac{1 - \nu^*}{E^*} (\lambda_s + \lambda_c + E \ln K)")
            elif config in ["b", "c"]:
                st.latex(r"F = \frac{1 - \nu^*}{E^*} (\lambda_s + E \ln K)")
            elif config == "d":
                st.latex(r"F = \frac{1 - \nu^*}{E^*} (E \ln K)")
            elif config in ["e", "f"]:
                st.latex(r"F = \frac{1 - \nu^*}{E^*} (\lambda_c + E \ln K)")
        
        # Saisie du diamètre extérieur de la plaque
        st.markdown("### Paramètre à saisir")
        A = st.number_input(
            "Diamètre extérieur de la plaque tubulaire A (mm)",
            value=2800.0, 
            min_value=1.0, 
            max_value=10000.0,
            help="Diamètre extérieur de la plaque tubulaire",
            key="A_diameter_utube_step5"
        )
        
        # Récupération des λ selon la configuration
        lambda_values = {}
        if config != "d":  # Toutes les configurations sauf d ont besoin de l'étape 4
            coeffs_etape4 = st.session_state.coefficients_calcules_utube[4]
            
            if config in ["a", "b", "c"] and 'calandre' in coeffs_etape4:
                lambda_values['lambda_s'] = coeffs_etape4['calandre']['lambda_s']
            
            if config in ["a", "e", "f"] and 'virole' in coeffs_etape4:
                lambda_values['lambda_c'] = coeffs_etape4['virole']['lambda_c']
        
        # Affichage des valeurs λ disponibles
        if lambda_values:
            st.markdown("### Coefficients λ récupérés des étapes précédentes")
            for key, value in lambda_values.items():
                st.write(f"**{key}** = {value:.6f}")
        
        if st.button(" Calculer K et F", key="calc_K_F_utube_step5"):
            import math
            
            st.markdown("###  Résultats des calculs")
            
            # 1. Calcul du rapport K
            K = A / D_o
            st.write(f"**K** = A / Dₒ = {A} / {D_o:.1f} = **{K:.4f}**")
            
            # 2. Calcul de ln(K)
            ln_K = math.log(K)
            st.write(f"**ln(K)** = ln({K:.4f}) = **{ln_K:.6f}**")
            
            # 3. Calcul du coefficient F selon la configuration
            st.markdown("#### Calcul du coefficient F")
            
            # Terme commun
            terme_commun = (1 - nu_star) / E_star
            terme_E_ln_K = E_plaque * ln_K
            
            st.write(f"**Terme commun :** (1 - ν*) / E* = (1 - {nu_star:.4f}) / {E_star:.0f} = **{terme_commun:.8f}**")
            st.write(f"**E ln(K) :** {E_plaque} × {ln_K:.6f} = **{terme_E_ln_K:.2f}**")
            
            # Calcul selon la configuration
            if config == "a":
                # Configuration a : λs + λc + E ln K
                lambda_s = lambda_values.get('lambda_s', 0)
                lambda_c = lambda_values.get('lambda_c', 0)
                terme_lambda = lambda_s + lambda_c + terme_E_ln_K
                F = terme_commun * terme_lambda
                
                st.write(f"**Configuration a :** λs + λc + E ln K")
                st.write(f"= {lambda_s:.6f} + {lambda_c:.6f} + {terme_E_ln_K:.2f}")
                st.write(f"= **{terme_lambda:.2f}**")
                
            elif config in ["b", "c"]:
                # Configurations b, c : λs + E ln K
                lambda_s = lambda_values.get('lambda_s', 0)
                terme_lambda = lambda_s + terme_E_ln_K
                F = terme_commun * terme_lambda
                
                st.write(f"**Configuration {config} :** λs + E ln K")
                st.write(f"= {lambda_s:.6f} + {terme_E_ln_K:.2f}")
                st.write(f"= **{terme_lambda:.2f}**")
                
            elif config == "d":
                # Configuration d : E ln K seulement
                terme_lambda = terme_E_ln_K
                F = terme_commun * terme_lambda
                
                st.write(f"**Configuration d :** E ln K")
                st.write(f"= **{terme_E_ln_K:.2f}**")
                
            elif config in ["e", "f"]:
                # Configurations e, f : λc + E ln K
                lambda_c = lambda_values.get('lambda_c', 0)
                terme_lambda = lambda_c + terme_E_ln_K
                F = terme_commun * terme_lambda
                
                st.write(f"**Configuration {config} :** λc + E ln K")
                st.write(f"= {lambda_c:.6f} + {terme_E_ln_K:.2f}")
                st.write(f"= **{terme_lambda:.2f}**")
            
            # Résultat final
            st.markdown("####  Résultats principaux")
            st.write(f"**F** = {terme_commun:.8f} × {terme_lambda:.2f} = **{F:.8f}**")
            
            # Stockage des résultats
            donnees_step5 = {
                'A': A,
                'K': K,
                'ln_K': ln_K,
                'E_star': E_star,
                'F': F,
                'terme_lambda': terme_lambda,
                'configuration': config
            }
            
            st.session_state.donnees_etapes_utube[5] = donnees_step5
            st.session_state.coefficients_calcules_utube[5] = {
                'K': K,
                'F': F,
                'E_star': E_star
            }
            
            st.success("✅ Étape 5 terminée - Rapport K et coefficient F calculés")
            
            with st.expander(" Détails complets des calculs"):
                st.markdown("### Paramètres d'entrée")
                st.write(f"- Diamètre extérieur plaque A = {A} mm")
                st.write(f"- Diamètre équivalent Dₒ = {D_o:.1f} mm")
                st.write(f"- Module Young plaque E = {E_plaque} MPa")
                st.write(f"- Rapport E*/E = {E_star_sur_E:.4f}")
                st.write(f"- Coefficient ν* = {nu_star:.4f}")
                
                st.markdown("### Résultats intermédiaires")
                st.write(f"- Module effectif E* = {E_star:.0f} MPa")
                st.write(f"- Rapport K = {K:.4f}")
                st.write(f"- ln(K) = {ln_K:.6f}")
                st.write(f"- Terme (1-ν*)/E* = {terme_commun:.8f}")
                
                if lambda_values:
                    st.markdown("### Coefficients λ utilisés")
                    for key, value in lambda_values.items():
                        st.write(f"- {key} = {value:.6f}")
                
                st.markdown("### Résultat final")
                st.write(f"**Coefficient F = {F:.8f}**")
        
        # NAVIGATION
        st.markdown("---")
        col1, col2 = st.columns(2)
        with col1:
            # Navigation conditionnelle selon la configuration
            if config == "d":
                if st.button("⬅ Étape 3", key="nav_back_5_utube"):
                    st.session_state.etape_actuelle_utube = 3
                    st.rerun()
            else:
                if st.button("⬅ Étape 4", key="nav_back_5_utube"):
                    st.session_state.etape_actuelle_utube = 4
                    st.rerun()
        
        with col2:
            if 5 in st.session_state.coefficients_calcules_utube:
                if st.button("Étape 6 ➡", key="nav_next_5_utube"):
                    st.session_state.etape_actuelle_utube = 6
                    st.rerun()
            else:
                st.button("Étape 6 ➡", disabled=True, help="Calculez d'abord K et F")



    elif st.session_state.etape_actuelle_utube == 6:
        st.markdown("## Étape 6 : Calcul du moment M* agissant sur le rebord de plaque tubulaire")
        st.markdown(f"**Configuration choisie :** {st.session_state.configuration_choisie_utube}")
        
        # Vérifier que l'étape 5 est complétée
        if 5 not in st.session_state.coefficients_calcules_utube:
            st.error(" Veuillez d'abord compléter l'étape 5 avant de continuer.")
            return
        
        # Récupération des données des étapes précédentes
        donnees_etape1 = st.session_state.donnees_etapes_utube[1]
        donnees_etape2 = st.session_state.donnees_etapes_utube[2]
        coeffs_etape1 = st.session_state.coefficients_calcules_utube[1]
        
        # Paramètres nécessaires
        config = donnees_etape2['configuration']
        D_o = coeffs_etape1['D_o']
        resultats_cas = donnees_etape2['resultats_cas']
        
        # Récupération des ω selon la configuration (si nécessaires)
        omega_values = {}
        if config == "a":
            # Configuration a : besoin de ωs et ωc
            coeffs_etape4 = st.session_state.coefficients_calcules_utube[4]
            omega_values['omega_s'] = coeffs_etape4['calandre']['omega_s']
            omega_values['omega_c'] = coeffs_etape4['virole']['omega_c']
        elif config in ["b", "c"]:
            # Configurations b, c : besoin de ωs seulement
            coeffs_etape4 = st.session_state.coefficients_calcules_utube[4]
            omega_values['omega_s'] = coeffs_etape4['calandre']['omega_s']
        elif config in ["e", "f"]:
            # Configurations e, f : besoin de ωc seulement
            coeffs_etape4 = st.session_state.coefficients_calcules_utube[4]
            omega_values['omega_c'] = coeffs_etape4['virole']['omega_c']
        # Configuration d : pas besoin d'ω
        
        st.info(f" **Configuration {config}** | Dₒ = {D_o:.1f} mm | 3 cas de charge disponibles")
        
        # Affichage de la formule spécifique à la configuration
        st.markdown("###  Formule M* pour cette configuration")
        if config == "a":
            st.latex(r"M^* = M_{TS} + \omega_c P_t - \omega_s P_s")
            st.success(" **Aucun paramètre supplémentaire nécessaire**")
            st.info("Tous les paramètres sont récupérés des étapes précédentes")
        elif config == "b":
            st.latex(r"M^* = M_{TS} - \omega_s P_s - \frac{(C - G_c)}{2\pi D_o} W_c")
            st.info("**Paramètres nécessaires :** C, Pt_fixe pour Wc, paramètres boulonnage")
        elif config == "c":
            st.latex(r"M^* = M_{TS} - \omega_s P_s - \frac{(G_1 - G_c)}{2\pi D_o} W_c")
            st.info("**Paramètres nécessaires :** G₁, Pt_fixe pour Wc, paramètres boulonnage")
        elif config == "d":
            st.latex(r"M^* = M_{TS} + \frac{(G_c - G_s)}{2\pi D_o} W_{max}")
            st.info("**Paramètres nécessaires :** Pt_fixe et Ps_fixe pour Wmax, paramètres boulonnage")
        elif config == "e":
            st.latex(r"M^* = M_{TS} + \omega_c P_t + \frac{(C - G_s)}{2\pi D_o} W_s")
            st.info("**Paramètres nécessaires :** C, Ps_fixe pour Ws, paramètres boulonnage")
        elif config == "f":
            st.latex(r"M^* = M_{TS} + \omega_c P_t + \frac{(G_1 - G_s)}{2\pi D_o} W_s")
            st.info("**Paramètres nécessaires :** G₁, Ps_fixe pour Ws, paramètres boulonnage")
        
        # Récupération des diamètres Gs et Gc selon la configuration
        if config in ["a", "b", "c"]:
            Gs_display = donnees_etape2.get('Gs', 0)
        else:  # config in ["d", "e", "f"]
            Gs_display = donnees_etape2['Gs']
        
        if config in ["a", "e", "f"]:
            Gc_display = donnees_etape2.get('Gc', 0)
        else:  # config in ["b", "c", "d"]
            Gc_display = donnees_etape2['Gc']
        
        # Affichage des diamètres récupérés
        if config != "a":
            st.markdown("###  Diamètres récupérés des étapes précédentes")
            col1, col2 = st.columns(2)
            with col1:
                if config in ["d", "e", "f"]:
                    st.write(f"**Gs** = {Gs_display} mm")
            with col2:
                if config in ["b", "c", "d"]:
                    st.write(f"**Gc** = {Gc_display} mm")
        
        # === SAISIE CONDITIONNELLE DES PARAMÈTRES ===
        
        # Variables d'initialisation
        C = None
        G1 = None
        Pt_fixe = None
        Ps_fixe = None
        Ab = Sa = Sb = m = y = b = None
        
        # Configuration a : aucun paramètre à demander
        if config == "a":
            st.markdown("###  Configuration a - Calcul direct")
            st.success("Aucun paramètre supplémentaire nécessaire. Le calcul utilise uniquement les données des étapes précédentes.")
        
        else:
            # Toutes les autres configurations nécessitent des paramètres
            
            # === 1. PARAMÈTRES GÉOMÉTRIQUES ===
            if config in ["b", "e"]:
                # Besoin de C
                st.markdown("###  Paramètre géométrique requis")
                C = st.number_input("Diamètre du cercle de boulons C (mm)",
                                value=2650.0, min_value=1.0, max_value=10000.0,
                                help="Bolt circle diameter",
                                key="C_utube_step6")
                
            elif config in ["c", "f"]:
                # Besoin de G1
                st.markdown("###  Paramètre géométrique requis")
                G1 = st.number_input("Point médian de contact entre bride et plaque tubulaire G1 (mm)",
                                    value=2600.0, min_value=1.0, max_value=10000.0,
                                    help="Point médian de contact bride-plaque",
                                    key="G1_utube_step6")
            
            # === 2. PRESSIONS FIXES POUR CALCUL DES FORCES W ===
            st.markdown("###  Pressions fixes pour calcul des forces de boulonnage")
            st.info(" Ces pressions sont utilisées uniquement pour calculer les forces W (différentes des pressions variables des cas de charge)")
            
            col1, col2 = st.columns(2)
            
            with col1:
                if config in ["b", "c", "d"]:
                    # Besoin de Pt_fixe pour calcul Wc
                    Pt_fixe = st.number_input("Pt fixe pour calcul Wc (MPa)",
                                            value=1.0, min_value=0.0, max_value=100.0,
                                            help="Pression fixe côté tubes pour calculer Wc",
                                            key="Pt_fixe_utube_step6")
            
            with col2:
                if config in ["d", "e", "f"]:
                    # Besoin de Ps_fixe pour calcul Ws
                    Ps_fixe = st.number_input("Ps fixe pour calcul Ws (MPa)",
                                            value=0.5, min_value=0.0, max_value=100.0,
                                            help="Pression fixe côté virole pour calculer Ws",
                                            key="Ps_fixe_utube_step6")
            
            # === 3. PARAMÈTRES DE BOULONNAGE ===
            st.markdown("### Paramètres de boulonnage")
            
            col1, col2 = st.columns(2)
            
            with col1:
                Ab = st.number_input("Section transversale du boulon Ab (mm²)",
                                    value=245.0, min_value=1.0, max_value=10000.0,
                                    help="Diamètre à fond de filet ou minimum",
                                    key="Ab_utube_step6")
                
                Sa = st.number_input("Contrainte admissible matériau boulon à température ambiante Sa (MPa)",
                                    value=138.0, min_value=1.0, max_value=1000.0,
                                    help="Contrainte admissible à température ambiante",
                                    key="Sa_utube_step6")
            
            with col2:
                Sb = st.number_input("Contrainte admissible matériau boulon à température de calcul Sb (MPa)",
                                    value=110.0, min_value=1.0, max_value=1000.0,
                                    help="Contrainte admissible à température de calcul",
                                    key="Sb_utube_step6")
            
            # === 4. COEFFICIENTS ASME ===
            st.markdown("###  Coefficients des tables ASME")
            st.info(" Référez-vous aux tables 2-5-1 (pages 355-356) et 2-5-2 (pages 357-358)")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                m = st.number_input("Coefficient m (table 2-5-1)",
                                value=3.0, min_value=0.1, max_value=10.0,
                                help="Coefficient m de la table 2-5-1",
                                key="m_coeff_utube_step6")
            
            with col2:
                y = st.number_input("Coefficient y (table 2-5-1)",
                                value=2.0, min_value=0.1, max_value=20.0,
                                help="Coefficient y de la table 2-5-1",
                                key="y_coeff_utube_step6")
            
            with col3:
                b = st.number_input("Coefficient b (table 2-5-2)",
                                value=0.5, min_value=0.1, max_value=20.0,
                                help="Coefficient b de la table 2-5-2",
                                key="b_coeff_utube_step6")
        
        # === CALCUL DES MOMENTS M* ===
        if st.button(" Calculer les moments M* pour tous les cas", key="calc_M_star_utube_step6"):
            import math
            
            st.markdown("###  Résultats des calculs")
            
            # === 1. CALCUL DES FORCES W (UNE SEULE FOIS AVEC PRESSIONS FIXES) ===
            
            Wc = 0
            Ws = 0
            Wmax = 0
            
            if config != "a":
                st.markdown("#### Calcul des forces de boulonnage (avec pressions fixes)")
                
                # Fonction de calcul d'une force W
                def calculer_force_W(G, P_fixe, nom_force):
                    Gm = G * m
                    Wm1 = 0.785 * (G**2) * P_fixe + (2 * b * 3.14 * Gm * P_fixe)
                    Wm2 = 3.14 * b * G * y
                    
                    Am1 = Wm1 / Sb
                    Am2 = Wm2 / Sa
                    Am = max(Am1, Am2)
                    
                    W = ((Am + Ab) * Sa) / 2
                    
                    st.write(f"**{nom_force} :** G = {G} mm, P = {P_fixe} MPa")
                    st.write(f"  - Wm1 = {Wm1:.2f} N, Wm2 = {Wm2:.2f} N")
                    st.write(f"  - Am = max({Am1:.2f}, {Am2:.2f}) = {Am:.2f} mm²")
                    st.write(f"  - **{nom_force} = {W:.2f} N**")
                    
                    return W
                
                # Calcul de Wc si nécessaire
                if config in ["b", "c", "d"]:
                    Wc = calculer_force_W(Gc_display, Pt_fixe, "Wc")
                
                # Calcul de Ws si nécessaire
                if config in ["d", "e", "f"]:
                    Ws = calculer_force_W(Gs_display, Ps_fixe, "Ws")
                
                # Calcul de Wmax si nécessaire
                if config == "d":
                    Wmax = max(Ws, Wc)
                    st.write(f"**Wmax = max(Ws, Wc) = max({Ws:.2f}, {Wc:.2f}) = {Wmax:.2f} N**")
                
                st.markdown("---")
            
            # === 2. CALCUL DE M* POUR CHAQUE CAS DE CHARGE ===
            
            resultats_M_star = {}
            
            st.markdown("#### Calcul de M* pour chaque cas de charge")
            
            # Boucle sur les 3 cas de charge
            for cas_name, cas_data in resultats_cas.items():
                st.markdown(f"##### {cas_name} - {cas_data['description']}")
                
                MTS = cas_data['MTS']
                Pt_cas = cas_data['Pt']  # Pression variable selon le cas
                Ps_cas = cas_data['Ps']  # Pression variable selon le cas
                
                st.write(f"**MTS** = {MTS:.2f} N⋅mm/mm")
                st.write(f"**Pt (cas)** = {Pt_cas} MPa | **Ps (cas)** = {Ps_cas} MPa")
                
                # Calcul du moment M* selon la configuration
                if config == "a":
                    omega_c = omega_values['omega_c']
                    omega_s = omega_values['omega_s']
                    M_star = MTS + omega_c * Pt_cas - omega_s * Ps_cas
                    
                    st.write(f"M* = MTS + ωc⋅Pt - ωs⋅Ps")
                    st.write(f"M* = {MTS:.2f} + {omega_c:.6f}×{Pt_cas} - {omega_s:.6f}×{Ps_cas}")
                    st.write(f"M* = {MTS:.2f} + {omega_c * Pt_cas:.2f} - {omega_s * Ps_cas:.2f}")
                    
                elif config == "b":
                    omega_s = omega_values['omega_s']
                    terme_geometrique = (C - Gc_display) / (2 * math.pi * D_o)
                    M_star = MTS - omega_s * Ps_cas - terme_geometrique * Wc
                    
                    st.write(f"M* = MTS - ωs⋅Ps - ((C - Gc)/(2πDo))⋅Wc")
                    st.write(f"M* = {MTS:.2f} - {omega_s:.6f}×{Ps_cas} - {terme_geometrique:.6f}×{Wc:.2f}")
                    st.write(f"M* = {MTS:.2f} - {omega_s * Ps_cas:.2f} - {terme_geometrique * Wc:.2f}")
                    
                elif config == "c":
                    omega_s = omega_values['omega_s']
                    terme_geometrique = (G1 - Gc_display) / (2 * math.pi * D_o)
                    M_star = MTS - omega_s * Ps_cas - terme_geometrique * Wc
                    
                    st.write(f"M* = MTS - ωs⋅Ps - ((G1 - Gc)/(2πDo))⋅Wc")
                    st.write(f"M* = {MTS:.2f} - {omega_s:.6f}×{Ps_cas} - {terme_geometrique:.6f}×{Wc:.2f}")
                    st.write(f"M* = {MTS:.2f} - {omega_s * Ps_cas:.2f} - {terme_geometrique * Wc:.2f}")
                    
                elif config == "d":
                    terme_geometrique = (Gc_display - Gs_display) / (2 * math.pi * D_o)
                    M_star = MTS + terme_geometrique * Wmax
                    
                    st.write(f"M* = MTS + ((Gc - Gs)/(2πDo))⋅Wmax")
                    st.write(f"M* = {MTS:.2f} + {terme_geometrique:.6f}×{Wmax:.2f}")
                    st.write(f"M* = {MTS:.2f} + {terme_geometrique * Wmax:.2f}")
                    
                elif config == "e":
                    omega_c = omega_values['omega_c']
                    terme_geometrique = (C - Gs_display) / (2 * math.pi * D_o)
                    M_star = MTS + omega_c * Pt_cas + terme_geometrique * Ws
                    
                    st.write(f"M* = MTS + ωc⋅Pt + ((C - Gs)/(2πDo))⋅Ws")
                    st.write(f"M* = {MTS:.2f} + {omega_c:.6f}×{Pt_cas} + {terme_geometrique:.6f}×{Ws:.2f}")
                    st.write(f"M* = {MTS:.2f} + {omega_c * Pt_cas:.2f} + {terme_geometrique * Ws:.2f}")
                    
                elif config == "f":
                    omega_c = omega_values['omega_c']
                    terme_geometrique = (G1 - Gs_display) / (2 * math.pi * D_o)
                    M_star = MTS + omega_c * Pt_cas + terme_geometrique * Ws
                    
                    st.write(f"M* = MTS + ωc⋅Pt + ((G1 - Gs)/(2πDo))⋅Ws")
                    st.write(f"M* = {MTS:.2f} + {omega_c:.6f}×{Pt_cas} + {terme_geometrique:.6f}×{Ws:.2f}")
                    st.write(f"M* = {MTS:.2f} + {omega_c * Pt_cas:.2f} + {terme_geometrique * Ws:.2f}")
                
                st.write(f"### **M* = {M_star:.2f} N⋅mm/mm**")
                
                # Stockage des résultats pour ce cas
                resultats_M_star[cas_name] = {
                    'MTS': MTS,
                    'Pt': Pt_cas,
                    'Ps': Ps_cas,
                    'M_star': M_star,
                    'Wc': Wc,
                    'Ws': Ws,
                    'Wmax': Wmax,
                    'description': cas_data['description']
                }
                
                st.markdown("---")
            
            # === 3. RÉSUMÉ FINAL ===
            st.markdown("## Résumé des moments M* calculés")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                cas1_data = resultats_M_star['Cas 1']
                st.markdown("** Cas 1**")
                st.markdown("*Pression côté tubes seulement*")
                st.write(f"Pt = {cas1_data['Pt']} MPa")
                st.write(f"Ps = {cas1_data['Ps']} MPa")
                st.write(f"**M* = {cas1_data['M_star']:.2f} N⋅mm/mm**")
            
            with col2:
                cas2_data = resultats_M_star['Cas 2']
                st.markdown("** Cas 2**")
                st.markdown("*Pression côté virole seulement*")
                st.write(f"Pt = {cas2_data['Pt']} MPa")
                st.write(f"Ps = {cas2_data['Ps']} MPa")
                st.write(f"**M* = {cas2_data['M_star']:.2f} N⋅mm/mm**")
            
            with col3:
                cas3_data = resultats_M_star['Cas 3']
                st.markdown("** Cas 3**")
                st.markdown("*Pression des deux côtés*")
                st.write(f"Pt = {cas3_data['Pt']} MPa")
                st.write(f"Ps = {cas3_data['Ps']} MPa")
                st.write(f"**M* = {cas3_data['M_star']:.2f} N⋅mm/mm**")
            
            # Stockage des données
            donnees_step6 = {
                'configuration': config,
                'C': C,
                'G1': G1,
                'Pt_fixe': Pt_fixe,
                'Ps_fixe': Ps_fixe,
                'Ab': Ab,
                'Sa': Sa,
                'Sb': Sb,
                'm': m,
                'y': y,
                'b': b,
                'resultats_M_star': resultats_M_star
            }
            
            st.session_state.donnees_etapes_utube[6] = donnees_step6
            st.session_state.coefficients_calcules_utube[6] = {
                'resultats_M_star': resultats_M_star
            }
            
            st.success(" Étape 6 terminée - Moments M* calculés pour tous les cas de charge")
            
            with st.expander(" Résumé complet des paramètres utilisés"):
                st.markdown("### Configuration et paramètres")
                st.write(f"- Configuration : {config}")
                st.write(f"- Diamètre équivalent Dₒ = {D_o:.1f} mm")
                
                if config != "a":
                    if C is not None:
                        st.write(f"- Diamètre cercle boulons C = {C} mm")
                    if G1 is not None:
                        st.write(f"- Point médian G1 = {G1} mm")
                    if Pt_fixe is not None:
                        st.write(f"- Pression fixe Pt = {Pt_fixe} MPa")
                    if Ps_fixe is not None:
                        st.write(f"- Pression fixe Ps = {Ps_fixe} MPa")
                    
                    st.write(f"- Section boulon Ab = {Ab} mm²")
                    st.write(f"- Contraintes : Sa = {Sa} MPa, Sb = {Sb} MPa")
                    st.write(f"- Coefficients ASME : m = {m}, y = {y}, b = {b}")
                
                if omega_values:
                    st.markdown("### Coefficients ω utilisés")
                    for key, value in omega_values.items():
                        st.write(f"- {key} = {value:.6f}")
                
                st.markdown("### Forces calculées")
                if Wc > 0:
                    st.write(f"- Wc = {Wc:.2f} N")
                if Ws > 0:
                    st.write(f"- Ws = {Ws:.2f} N")
                if Wmax > 0:
                    st.write(f"- Wmax = {Wmax:.2f} N")
        
        # NAVIGATION
        st.markdown("---")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("⬅ Étape 5", key="nav_back_6_utube"):
                st.session_state.etape_actuelle_utube = 5
                st.rerun()
        
        with col2:
            if 6 in st.session_state.coefficients_calcules_utube:
                if st.button("Étape 7 ➡", key="nav_next_6_utube"):
                    st.session_state.etape_actuelle_utube = 7
                    st.rerun()
            else:
                st.button("Étape 7 ➡", disabled=True, help="Calculez d'abord les moments M*")

    elif st.session_state.etape_actuelle_utube == 7:
        st.markdown("## Étape 7 : Calcul des moments de flexion maximaux")
        st.markdown(f"**Configuration choisie :** {st.session_state.configuration_choisie_utube}")
        
        # Vérifier que l'étape 6 est complétée
        if 6 not in st.session_state.coefficients_calcules_utube:
            st.error(" Veuillez d'abord compléter l'étape 6 avant de continuer.")
            return
        
        # Récupération des données des étapes précédentes
        donnees_etape2 = st.session_state.donnees_etapes_utube[2]
        donnees_etape3 = st.session_state.donnees_etapes_utube[3]
        donnees_etape5 = st.session_state.donnees_etapes_utube[5]
        donnees_etape6 = st.session_state.donnees_etapes_utube[6]
        coeffs_etape1 = st.session_state.coefficients_calcules_utube[1]
        coeffs_etape3 = st.session_state.coefficients_calcules_utube[3]
        coeffs_etape5 = st.session_state.coefficients_calcules_utube[5]
        coeffs_etape6 = st.session_state.coefficients_calcules_utube[6]
        
        # Paramètres nécessaires
        config = donnees_etape2['configuration']
        D_o = coeffs_etape1['D_o']
        nu_star = coeffs_etape3['nu_star']
        F = coeffs_etape5['F']
        resultats_M_star = coeffs_etape6['resultats_M_star']
        resultats_cas_etape2 = donnees_etape2['resultats_cas']
        
        st.info(f" **Configuration {config}** | Dₒ = {D_o:.1f} mm | ν* = {nu_star:.4f} | F = {F:.8f}")
        
        # Affichage des formules communes
        st.markdown("###  Formules communes à toutes les configurations")
        
        with st.expander(" Formules détaillées"):
            st.markdown("####  Moment à la périphérie Mp")
            st.latex(r"M_p = \frac{M^* - \frac{D_o^2}{32} F (P_s - P_t)}{1 + F}")
            
            st.markdown("####  Moment au centre Mo")
            st.latex(r"M_o = M_p + \frac{D_o^2}{64} (3 + \nu^*)(P_s - P_t)")
            
            st.markdown("####  Moment maximal M")
            st.latex(r"M = \text{MAX}[|M_p|, |M_o|]")
            
            st.markdown("#### Paramètres utilisés")
            st.write("- M* : moment calculé à l'étape 6")
            st.write("- Dₒ : diamètre équivalent (étape 1)")
            st.write("- F : coefficient calculé à l'étape 5")
            st.write("- ν* : coefficient de Poisson effectif (étape 3)")
            st.write("- Ps, Pt : pressions selon les cas de charge (étape 2)")
        
        # Calcul des moments pour chaque cas
        if st.button(" Calculer les moments de flexion pour tous les cas", key="calc_moments_flexion_step7"):
            st.markdown("###  Résultats des calculs")
            
            # Stockage des résultats
            resultats_step7 = {}
            
            # Boucle sur les 3 cas de charge
            for cas_name in resultats_M_star.keys():
                st.markdown(f"####  {cas_name} - {resultats_M_star[cas_name]['description']}")
                
                # Récupération des données pour ce cas
                M_star = resultats_M_star[cas_name]['M_star']
                Pt_cas = resultats_M_star[cas_name]['Pt']
                Ps_cas = resultats_M_star[cas_name]['Ps']
                
                st.write(f"**Données d'entrée :**")
                st.write(f"- M* = {M_star:.2f} N⋅mm/mm")
                st.write(f"- Pt = {Pt_cas} MPa")
                st.write(f"- Ps = {Ps_cas} MPa")
                st.write(f"- Ps - Pt = {Ps_cas - Pt_cas} MPa")
                
                # 1. Calcul de Mp
                terme_numerateur_Mp = M_star - ((D_o**2) / 32) * F * (Ps_cas - Pt_cas)
                denominateur_Mp = 1 + F
                Mp = terme_numerateur_Mp / denominateur_Mp
                
                st.write(f"**Calcul Mp :**")
                st.write(f"Mp = [M* - (Dₒ²/32)⋅F⋅(Ps - Pt)] / (1 + F)")
                st.write(f"Mp = [{M_star:.2f} - ({D_o:.1f}²/32)⋅{F:.8f}⋅{Ps_cas - Pt_cas}] / (1 + {F:.8f})")
                st.write(f"Mp = [{M_star:.2f} - {((D_o**2) / 32) * F * (Ps_cas - Pt_cas):.2f}] / {denominateur_Mp:.8f}")
                st.write(f"Mp = {terme_numerateur_Mp:.2f} / {denominateur_Mp:.8f}")
                st.write(f"**Mp = {Mp:.2f} N⋅mm/mm**")
                
                # 2. Calcul de Mo
                terme_correction_Mo = ((D_o**2) / 64) * (3 + nu_star) * (Ps_cas - Pt_cas)
                Mo = Mp + terme_correction_Mo
                
                st.write(f"**Calcul Mo :**")
                st.write(f"Mo = Mp + (Dₒ²/64)⋅(3 + ν*)⋅(Ps - Pt)")
                st.write(f"Mo = {Mp:.2f} + ({D_o:.1f}²/64)⋅(3 + {nu_star:.4f})⋅{Ps_cas - Pt_cas}")
                st.write(f"Mo = {Mp:.2f} + {terme_correction_Mo:.2f}")
                st.write(f"**Mo = {Mo:.2f} N⋅mm/mm**")
                
                # 3. Calcul du moment maximal M
                Mp_abs = abs(Mp)
                Mo_abs = abs(Mo)
                M_max = max(Mp_abs, Mo_abs)
                
                # Déterminer où se trouve le maximum
                if Mp_abs > Mo_abs:
                    localisation_max = "périphérie (Mp)"
                elif Mo_abs > Mp_abs:
                    localisation_max = "centre (Mo)"
                else:
                    localisation_max = "périphérie et centre (égaux)"
                
                st.write(f"**Calcul moment maximal M :**")
                st.write(f"|Mp| = |{Mp:.2f}| = {Mp_abs:.2f} N⋅mm/mm")
                st.write(f"|Mo| = |{Mo:.2f}| = {Mo_abs:.2f} N⋅mm/mm")
                st.write(f"**M = MAX[|Mp|, |Mo|] = {M_max:.2f} N⋅mm/mm**")
                st.write(f" **Maximum situé à la {localisation_max}**")
                
                # Stockage des résultats pour ce cas
                resultats_step7[cas_name] = {
                    'M_star': M_star,
                    'Pt': Pt_cas,
                    'Ps': Ps_cas,
                    'Mp': Mp,
                    'Mo': Mo,
                    'Mp_abs': Mp_abs,
                    'Mo_abs': Mo_abs,
                    'M_max': M_max,
                    'localisation_max': localisation_max,
                    'description': resultats_M_star[cas_name]['description']
                }
                
                st.markdown("---")
            
            # Résumé final
            st.markdown("##  Résumé des moments de flexion maximaux")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                cas1_data = resultats_step7['Cas 1']
                st.markdown("** Cas 1**")
                st.markdown("*Pression côté tubes seulement*")
                st.write(f"Mp = {cas1_data['Mp']:.2f} N⋅mm/mm")
                st.write(f"Mo = {cas1_data['Mo']:.2f} N⋅mm/mm")
                st.write(f"**M = {cas1_data['M_max']:.2f} N⋅mm/mm**")
                st.write(f" *{cas1_data['localisation_max']}*")
            
            with col2:
                cas2_data = resultats_step7['Cas 2']
                st.markdown("** Cas 2**")
                st.markdown("*Pression côté virole seulement*")
                st.write(f"Mp = {cas2_data['Mp']:.2f} N⋅mm/mm")
                st.write(f"Mo = {cas2_data['Mo']:.2f} N⋅mm/mm")
                st.write(f"**M = {cas2_data['M_max']:.2f} N⋅mm/mm**")
                st.write(f" *{cas2_data['localisation_max']}*")
            
            with col3:
                cas3_data = resultats_step7['Cas 3']
                st.markdown("** Cas 3**")
                st.markdown("*Pression des deux côtés*")
                st.write(f"Mp = {cas3_data['Mp']:.2f} N⋅mm/mm")
                st.write(f"Mo = {cas3_data['Mo']:.2f} N⋅mm/mm")
                st.write(f"**M = {cas3_data['M_max']:.2f} N⋅mm/mm**")
                st.write(f" *{cas3_data['localisation_max']}*")
            
            # Identification du cas critique global
            M_max_global = max([data['M_max'] for data in resultats_step7.values()])
            cas_critique = None
            for cas_name, data in resultats_step7.items():
                if data['M_max'] == M_max_global:
                    cas_critique = cas_name
                    break
            
            st.markdown("###  Cas critique global")
            st.success(f"**{cas_critique}** présente le moment maximal : **{M_max_global:.2f} N⋅mm/mm**")
            
            # Stockage des données
            donnees_step7 = {
                'configuration': config,
                'D_o': D_o,
                'nu_star': nu_star,
                'F': F,
                'resultats_step7': resultats_step7,
                'cas_critique': cas_critique,
                'M_max_global': M_max_global
            }
            
            st.session_state.donnees_etapes_utube[7] = donnees_step7
            st.session_state.coefficients_calcules_utube[7] = {
                'resultats_step7': resultats_step7,
                'cas_critique': cas_critique,
                'M_max_global': M_max_global
            }
            
            st.success(" Étape 7 terminée - Moments de flexion maximaux calculés pour tous les cas")
            
            with st.expander(" Tableau récapitulatif détaillé"):
                st.markdown("### Résultats détaillés par cas")
                
                # Création d'un tableau récapitulatif
                
                
                data_tableau = []
                for cas_name, data in resultats_step7.items():
                    data_tableau.append({
                        'Cas': cas_name,
                        'Description': data['description'],
                        'M* (N⋅mm/mm)': f"{data['M_star']:.2f}",
                        'Pt (MPa)': data['Pt'],
                        'Ps (MPa)': data['Ps'],
                        'Mp (N⋅mm/mm)': f"{data['Mp']:.2f}",
                        'Mo (N⋅mm/mm)': f"{data['Mo']:.2f}",
                        '|Mp| (N⋅mm/mm)': f"{data['Mp_abs']:.2f}",
                        '|Mo| (N⋅mm/mm)': f"{data['Mo_abs']:.2f}",
                        'M max (N⋅mm/mm)': f"{data['M_max']:.2f}",
                        'Localisation max': data['localisation_max']
                    })
                
                df = pd.DataFrame(data_tableau)
                st.dataframe(df, use_container_width=True)
                
                st.markdown("### Paramètres utilisés")
                st.write(f"- Configuration : {config}")
                st.write(f"- Diamètre équivalent Dₒ = {D_o:.1f} mm")
                st.write(f"- Coefficient de Poisson ν* = {nu_star:.4f}")
                st.write(f"- Coefficient F = {F:.8f}")
                
                st.markdown("### Formules appliquées")
                st.code(f"""
    Mp = [M* - (Dₒ²/32) × F × (Ps - Pt)] / (1 + F)
    Mo = Mp + (Dₒ²/64) × (3 + ν*) × (Ps - Pt)
    M = MAX[|Mp|, |Mo|]

    Avec :
    - Dₒ² = {D_o**2:.0f} mm²
    - Dₒ²/32 = {(D_o**2)/32:.2f}
    - Dₒ²/64 = {(D_o**2)/64:.2f}
    - (3 + ν*) = {3 + nu_star:.4f}
    - (1 + F) = {1 + F:.8f}
                """, language="text")
        
        # NAVIGATION
        st.markdown("---")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("⬅ Étape 6", key="nav_back_7_utube"):
                st.session_state.etape_actuelle_utube = 6
                st.rerun()
        
        with col2:
            if 7 in st.session_state.coefficients_calcules_utube:
                if st.button("Étape 8 ➡", key="nav_next_7_utube"):
                    st.session_state.etape_actuelle_utube = 8
                    st.rerun()
            else:
                st.button("Étape 8 ➡", disabled=True, help="Calculez d'abord les moments de flexion")

    elif st.session_state.etape_actuelle_utube == 8:
        st.markdown("## Étape 8 : Calcul de la contrainte de flexion de la plaque tubulaire")
        st.markdown(f"**Configuration choisie :** {st.session_state.configuration_choisie_utube}")
        
        # Vérifier que l'étape 7 est complétée
        if 7 not in st.session_state.coefficients_calcules_utube:
            st.error(" Veuillez d'abord compléter l'étape 7 avant de continuer.")
            return
        
        # Récupération des données des étapes précédentes
        donnees_etape1 = st.session_state.donnees_etapes_utube[1]
        donnees_etape2 = st.session_state.donnees_etapes_utube[2]
        donnees_etape7 = st.session_state.donnees_etapes_utube[7]
        coeffs_etape1 = st.session_state.coefficients_calcules_utube[1]
        coeffs_etape7 = st.session_state.coefficients_calcules_utube[7]
        
        # Paramètres nécessaires
        config = donnees_etape2['configuration']
        h = donnees_etape1['h']  # Épaisseur plaque tubulaire
        h_prime_g = coeffs_etape1['h_prime_g']  # h'g calculé à l'étape 1
        mu_e = coeffs_etape1['mu_e']  # μₑ (efficacité ligament flexion) calculé à l'étape 1
        resultats_step7 = coeffs_etape7['resultats_step7']
        
        # Récupération de la contrainte admissible par défaut si disponible
        if 'materiau_plaque' in donnees_etape1:
            S_materiau_defaut = donnees_etape1['materiau_plaque']['S']
        else:
            S_materiau_defaut = 138.0  # Valeur par défaut
        
        st.info(f" **Configuration {config}** | h = {h} mm | h'g = {h_prime_g:.3f} mm | μₑ = {mu_e:.4f}")
        
        # Affichage de la formule et du critère
        st.markdown("###  Formule de contrainte de flexion")
        
        with st.expander(" Formule et critères détaillés"):
            st.markdown("#### Formule de contrainte σ")
            st.latex(r"\sigma = \frac{6M}{\mu_e(h - h'_g)^2}")
            
            st.markdown("#### Critère d'acceptation")
            st.latex(r"\sigma \leq 2S")
            
            st.markdown("**Où :**")
            st.write("- σ : contrainte de flexion (MPa)")
            st.write("- M : moment maximal de l'étape 7 (N⋅mm/mm)")
            st.write("- μₑ : efficacité ligament flexion calculée à l'étape 1")
            st.write("- h : épaisseur plaque tubulaire (mm)")
            st.write("- h'g : profondeur effective de gorge calculée à l'étape 1 (mm)")
            st.write("- S : contrainte admissible du matériau (MPa)")
            
            st.markdown("#### Action si critère non respecté")
            st.warning("Si σ > 2S, augmenter l'épaisseur h et retourner à l'étape 1")
        
        # Saisie de la contrainte admissible
        st.markdown("###  Contrainte admissible du matériau")
        
        S = st.number_input("Contrainte admissible S du matériau de la plaque tubulaire (MPa)",
                        value=float(S_materiau_defaut), min_value=1.0, max_value=1000.0,
                        help="Contrainte admissible du matériau selon ASME",
                        key="S_materiau_step8")
        
        limite_admissible = 2 * S
        st.write(f"**Limite admissible :** 2S = 2 × {S} = **{limite_admissible} MPa**")
        
        # Calcul des contraintes pour chaque cas
        if st.button(" Calculer les contraintes de flexion pour tous les cas", key="calc_contraintes_step8"):
            st.markdown("### Résultats des calculs de contraintes")
            
            # Calcul du dénominateur commun avec h'g
            epaisseur_effective = h - h_prime_g
            denominateur_commun = mu_e * (epaisseur_effective**2)
            
            st.markdown("#### Paramètres de calcul")
            st.write(f"- Épaisseur plaque : h = {h} mm")
            st.write(f"- Profondeur effective gorge : h'g = {h_prime_g:.3f} mm")
            st.write(f"- Épaisseur nette : h - h'g = {h} - {h_prime_g:.3f} = **{epaisseur_effective:.3f} mm**")
            st.write(f"- (h - h'g)² = {epaisseur_effective:.3f}² = **{epaisseur_effective**2:.6f} mm²**")
            st.write(f"- μₑ = {mu_e:.4f} (efficacité ligament flexion)")
            st.write(f"- μₑ × (h - h'g)² = {mu_e:.4f} × {epaisseur_effective**2:.6f} = **{denominateur_commun:.6f}**")
            
            st.markdown("---")
            
            # Stockage des résultats
            resultats_step8 = {}
            toutes_contraintes_ok = True
            cas_critique_contrainte = None
            contrainte_max = 0
            
            # Boucle sur les 3 cas de charge
            for cas_name, data_step7 in resultats_step7.items():
                st.markdown(f"#### {cas_name} - {data_step7['description']}")
                
                # Récupération du moment maximal M de l'étape 7
                M = data_step7['M_max']
                localisation = data_step7['localisation_max']
                
                st.write(f"**Données d'entrée :**")
                st.write(f"- Moment maximal M = {M:.2f} N⋅mm/mm")
                st.write(f"- Localisation du maximum : {localisation}")
                
                # Calcul de la contrainte σ
                numerateur = 6 * M
                sigma = numerateur / denominateur_commun
                
                st.write(f"**Calcul de la contrainte σ :**")
                st.write(f"σ = 6M / [μₑ × (h - h'g)²]")
                st.write(f"σ = (6 × {M:.2f}) / {denominateur_commun:.6f}")
                st.write(f"σ = {numerateur:.2f} / {denominateur_commun:.6f}")
                st.write(f"**σ = {sigma:.2f} MPa**")
                
                # Vérification du critère
                critere_respecte = sigma <= limite_admissible
                marge_securite = limite_admissible - sigma
                pourcentage_utilisation = (sigma / limite_admissible) * 100
                
                st.write(f"**Vérification du critère :**")
                st.write(f"σ = {sigma:.2f} MPa")
                st.write(f"2S = {limite_admissible:.2f} MPa")
                st.write(f"Marge de sécurité = {marge_securite:.2f} MPa")
                st.write(f"Utilisation = {pourcentage_utilisation:.1f}% de la limite")
                
                if critere_respecte:
                    st.success(f" **Critère respecté** : σ ≤ 2S ({sigma:.2f} ≤ {limite_admissible:.2f})")
                else:
                    st.error(f" **Critère non respecté** : σ > 2S ({sigma:.2f} > {limite_admissible:.2f})")
                    toutes_contraintes_ok = False
                
                # Suivi du cas le plus critique
                if sigma > contrainte_max:
                    contrainte_max = sigma
                    cas_critique_contrainte = cas_name
                
                # Stockage des résultats pour ce cas
                resultats_step8[cas_name] = {
                    'M_max': M,
                    'localisation': localisation,
                    'sigma': sigma,
                    'critere_respecte': critere_respecte,
                    'marge_securite': marge_securite,
                    'pourcentage_utilisation': pourcentage_utilisation,
                    'description': data_step7['description']
                }
                
                st.markdown("---")
            
            # Résumé final
            st.markdown("## Résumé des contraintes calculées")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                cas1_data = resultats_step8['Cas 1']
                st.markdown("** Cas 1**")
                st.markdown("*Pression côté tubes seulement*")
                st.write(f"M = {cas1_data['M_max']:.2f} N⋅mm/mm")
                st.write(f"**σ = {cas1_data['sigma']:.2f} MPa**")
                st.write(f"Utilisation: {cas1_data['pourcentage_utilisation']:.1f}%")
                if cas1_data['critere_respecte']:
                    st.success("✅ OK")
                else:
                    st.error("❌ NOK")
            
            with col2:
                cas2_data = resultats_step8['Cas 2']
                st.markdown("** Cas 2**")
                st.markdown("*Pression côté virole seulement*")
                st.write(f"M = {cas2_data['M_max']:.2f} N⋅mm/mm")
                st.write(f"**σ = {cas2_data['sigma']:.2f} MPa**")
                st.write(f"Utilisation: {cas2_data['pourcentage_utilisation']:.1f}%")
                if cas2_data['critere_respecte']:
                    st.success("✅ OK")
                else:
                    st.error("❌ NOK")
            
            with col3:
                cas3_data = resultats_step8['Cas 3']
                st.markdown("** Cas 3**")
                st.markdown("*Pression des deux côtés*")
                st.write(f"M = {cas3_data['M_max']:.2f} N⋅mm/mm")
                st.write(f"**σ = {cas3_data['sigma']:.2f} MPa**")
                st.write(f"Utilisation: {cas3_data['pourcentage_utilisation']:.1f}%")
                if cas3_data['critere_respecte']:
                    st.success("✅ OK")
                else:
                    st.error("❌ NOK")
            
            # Verdict final
            st.markdown("###  Verdict final")
            
            if toutes_contraintes_ok:
                st.success(f" **VALIDATION RÉUSSIE !** Toutes les contraintes respectent le critère σ ≤ 2S")
                st.success(f" **L'épaisseur h = {h} mm est acceptable pour la flexion**")
                st.info(f" Cas critique : **{cas_critique_contrainte}** avec σ = {contrainte_max:.2f} MPa")
            else:
                st.error(f" **VALIDATION ÉCHOUÉE !** Au moins une contrainte dépasse le critère")
                st.error(f" **Action requise : Augmenter l'épaisseur h et retourner à l'étape 1**")
                st.warning(f" Cas critique : **{cas_critique_contrainte}** avec σ = {contrainte_max:.2f} MPa > {limite_admissible:.2f} MPa")
                
                # Suggestion d'épaisseur minimale
                import math
                facteur_augmentation = contrainte_max / limite_admissible
                h_min_suggere = h + (h_prime_g * (math.sqrt(facteur_augmentation) - 1))
                st.info(f" **Suggestion :** Essayer h ≥ {h_min_suggere:.1f} mm (estimation basée sur le cas critique)")
            
            # Stockage des données
            donnees_step8 = {
                'configuration': config,
                'h': h,
                'h_prime_g': h_prime_g,
                'mu_e': mu_e,
                'S': S,
                'limite_admissible': limite_admissible,
                'resultats_step8': resultats_step8,
                'toutes_contraintes_ok': toutes_contraintes_ok,
                'cas_critique_contrainte': cas_critique_contrainte,
                'contrainte_max': contrainte_max
            }
            
            st.session_state.donnees_etapes_utube[8] = donnees_step8
            st.session_state.coefficients_calcules_utube[8] = {
                'mu_e': mu_e,
                'resultats_step8': resultats_step8,
                'validation_ok': toutes_contraintes_ok,
                'cas_critique': cas_critique_contrainte,
                'contrainte_max': contrainte_max
            }
            
                       
            with st.expander(" Tableau récapitulatif détaillé"):
                st.markdown("### Résultats détaillés par cas")
                
                # Création d'un tableau récapitulatif
                              
                data_tableau = []
                for cas_name, data in resultats_step8.items():
                    data_tableau.append({
                        'Cas': cas_name,
                        'Description': data['description'],
                        'M (N⋅mm/mm)': f"{data['M_max']:.2f}",
                        'σ (MPa)': f"{data['sigma']:.2f}",
                        'Limite 2S (MPa)': f"{limite_admissible:.2f}",
                        'Marge (MPa)': f"{data['marge_securite']:.2f}",
                        'Utilisation (%)': f"{data['pourcentage_utilisation']:.1f}%",
                        'Critère': " OK" if data['critere_respecte'] else "❌ NOK",
                        'Localisation max': data['localisation']
                    })
                
                df = pd.DataFrame(data_tableau)
                st.dataframe(df, use_container_width=True)
                
                st.markdown("### Paramètres de calcul")
                st.write(f"- Configuration : {config}")
                st.write(f"- Épaisseur plaque h = {h} mm")
                st.write(f"- Profondeur effective gorge h'g = {h_prime_g:.3f} mm")
                st.write(f"- Épaisseur nette (h - h'g) = {h - h_prime_g:.3f} mm")
                st.write(f"- Efficacité ligament flexion μₑ = {mu_e:.4f}")
                st.write(f"- Contrainte admissible S = {S} MPa")
                st.write(f"- Limite admissible 2S = {limite_admissible} MPa")
                
                st.markdown("### Formule appliquée")
                st.code(f"""
    σ = 6M / [μₑ × (h - h'g)²]

    Avec :
    - μₑ = {mu_e:.4f} (efficacité ligament flexion de l'étape 1)
    - h - h'g = {h} - {h_prime_g:.3f} = {h - h_prime_g:.3f} mm
    - (h - h'g)² = {(h - h_prime_g)**2:.6f} mm²
    - μₑ × (h - h'g)² = {mu_e:.4f} × {(h - h_prime_g)**2:.6f} = {denominateur_commun:.6f}
    - Critère : σ ≤ 2S = {limite_admissible:.2f} MPa
                """, language="text")
        
        # Bouton pour recommencer avec nouvelle épaisseur (si échec)
        if 8 in st.session_state.coefficients_calcules_utube:
            if not st.session_state.coefficients_calcules_utube[8]['validation_ok']:
                st.markdown("---")
                st.markdown("###  Recommencer avec une nouvelle épaisseur")
                
                # Suggestion d'épaisseur
                import math
                contrainte_max_actuelle = st.session_state.coefficients_calcules_utube[8]['contrainte_max']
                facteur = contrainte_max_actuelle / limite_admissible
                h_suggere = h + (h_prime_g * (math.sqrt(facteur) - 1)) * 1.1  # +10% de marge
                
                col1, col2 = st.columns(2)
                with col1:
                    nouvelle_h = st.number_input("Nouvelle épaisseur h (mm)",
                                            value=h_suggere, min_value=1.0, max_value=1000.0,
                                            help="Épaisseur augmentée",
                                            key="nouvelle_h_step8")
                
                with col2:
                    if st.button(" Retourner à l'étape 1 avec nouvelle épaisseur", key="restart_step1"):
                        # Mise à jour de l'épaisseur et redirection vers étape 1
                        st.session_state.donnees_etapes_utube[1]['h'] = nouvelle_h
                        st.session_state.etape_actuelle_utube = 1
                        # Effacement des calculs suivants
                        for etape in range(2, 9):
                            if etape in st.session_state.donnees_etapes_utube:
                                del st.session_state.donnees_etapes_utube[etape]
                            if etape in st.session_state.coefficients_calcules_utube:
                                del st.session_state.coefficients_calcules_utube[etape]
                        st.rerun()
        
        # NAVIGATION
        st.markdown("---")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("⬅ Étape 7", key="nav_back_8_utube"):
                st.session_state.etape_actuelle_utube = 7
                st.rerun()
        
        with col2:
            if 8 in st.session_state.coefficients_calcules_utube:
                if st.button("Étape 9 ➡", key="nav_next_8_utube"):
                    st.session_state.etape_actuelle_utube = 9
                    st.rerun()
            else:
                st.button("Étape 9 ➡", disabled=True, help="Calculez d'abord les contraintes")
   
   
    elif st.session_state.etape_actuelle_utube == 9:
        st.markdown("## Étape 9 : Vérification du cisaillement UHX-12.5.9 pour tous les cas")
        st.markdown(f"**Configuration choisie :** {st.session_state.configuration_choisie_utube}")
        
        # Vérifier que les étapes précédentes sont complétées
        etapes_requises = [1, 2, 7]
        for etape in etapes_requises:
            if etape not in st.session_state.coefficients_calcules_utube:
                st.error(f" Veuillez d'abord compléter l'étape {etape} avant de continuer.")
                return
        
        # Récupération des données des étapes précédentes
        donnees_etape1 = st.session_state.donnees_etapes_utube[1]
        donnees_etape2 = st.session_state.donnees_etapes_utube[2]
        donnees_etape7 = st.session_state.donnees_etapes_utube[7]
        coeffs_etape1 = st.session_state.coefficients_calcules_utube[1]
        
        # Récupération des paramètres nécessaires
        mu = coeffs_etape1['mu']  # Efficacité ligament cisaillement (étape 1)
        D_o = coeffs_etape1['D_o']  # Diamètre équivalent (étape 1)
        h = donnees_etape1['h']  # Épaisseur plaque tubulaire (étape 1)
        
        # ✅ RÉCUPÉRATION DES 3 CAS DE CHARGE DEPUIS L'ÉTAPE 2
        resultats_cas_etape2 = donnees_etape2['resultats_cas']
        
        st.info(f" **Paramètres récupérés :**")
        st.write(f"• **μ** = {mu:.4f} (efficacité ligament cisaillement)")
        st.write(f"• **Dₒ** = {D_o:.1f} mm (diamètre équivalent)")
        st.write(f"• **h** = {h} mm (épaisseur plaque tubulaire)")
        
        # Affichage des 3 cas de charge de l'étape 2
        st.markdown("###  Cas de charge récupérés de l'étape 2")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            cas1_data = resultats_cas_etape2['Cas 1']
            st.markdown("** Cas 1**")
            st.write(f"*{cas1_data['description']}*")
            st.write(f"Pt = {cas1_data['Pt']} MPa")
            st.write(f"Ps = {cas1_data['Ps']} MPa")
        
        with col2:
            cas2_data = resultats_cas_etape2['Cas 2']
            st.markdown("** Cas 2**")
            st.write(f"*{cas2_data['description']}*")
            st.write(f"Pt = {cas2_data['Pt']} MPa")
            st.write(f"Ps = {cas2_data['Ps']} MPa")
        
        with col3:
            cas3_data = resultats_cas_etape2['Cas 3']
            st.markdown("** Cas 3**")
            st.write(f"*{cas3_data['description']}*")
            st.write(f"Pt = {cas3_data['Pt']} MPa")
            st.write(f"Ps = {cas3_data['Ps']} MPa")
        
        # Affichage des formules et critères UHX-12.5.9
        with st.expander(" Formules et critères selon ASME UHX-12.5.9"):
            st.info(" **Référence :** Voir norme ASME UHX-12.5.9 pour les définitions détaillées de Aₚ et Cₚ")
            
            st.markdown("#### Formule 1 - Calcul conservatif")
            st.latex(r"\tau = \left(\frac{1}{4\mu}\right)\left(\frac{D_o}{h}\right)|P_s - P_t|")
            
            st.markdown("#### Condition pour formule 2")
            st.latex(r"|P_s - P_t| > \frac{3.2S\mu h}{D_o}")
            
            st.markdown("#### Formule 2 - Calcul plus précis")
            st.latex(r"\tau = \left(\frac{1}{4\mu}\right)\left(\frac{1}{h}\right)\left(\frac{4A_p}{C_p}\right)|P_s - P_t|")
            
            st.markdown("#### Critère d'acceptation")
            st.latex(r"\tau \leq 0.8S")
        
        # Paramètres additionnels nécessaires pour UHX-12.5.9
        st.markdown("### Paramètres additionnels pour UHX-12.5.9")
        
        col1, col2 = st.columns(2)
        
        with col1:
            S = st.number_input(
                "Contrainte admissible S (MPa)",
                value=138.0,
                min_value=1.0,
                max_value=1000.0,
                help="Contrainte admissible du matériau de la plaque tubulaire",
                key="S_cisaillement_utube"
            )
            
            Ap = st.number_input(
                "Surface Aₚ (mm²)",
                value=4500000.0,
                min_value=1.0,
                max_value=100000000.0,
                help="Surface totale délimitée par Cₚ selon Fig. UHX-12.2",
                key="Ap_cisaillement_utube"
            )
        
        with col2:
            Cp = st.number_input(
                "Périmètre Cₚ (mm)",
                value=8000.0,
                min_value=1.0,
                max_value=100000.0,
                help="Périmètre du layout des tubes mesuré par incréments d'un pas de tube",
                key="Cp_cisaillement_utube"
            )
        
        # Calculs selon UHX-12.5.9 POUR TOUS LES CAS
        if st.button(" Effectuer la vérification UHX-12.5.9 pour tous les cas", key="calc_cisaillement_tous_cas_utube"):
            st.markdown("### Calculs de vérification du cisaillement pour tous les cas")
            
            # Calcul de la condition limite (identique pour tous les cas)
            condition_limite = (3.2 * S * mu * h) / D_o
            limite_admissible = 0.8 * S
            
            st.info(f"**Condition pour formule 2 :** |Ps - Pt| > {condition_limite:.3f} MPa")
            st.info(f"**Limite admissible :** τ ≤ {limite_admissible:.1f} MPa")
            
            # Stockage des résultats pour tous les cas
            resultats_verification = {}
            
            # BOUCLE SUR LES 3 CAS DE CHARGE
            for nom_cas, data_cas in resultats_cas_etape2.items():
                st.markdown(f"## {nom_cas} - {data_cas['description']}")
                
                Pt = data_cas['Pt']
                Ps = data_cas['Ps']
                
                # Calcul de la différence de pression
                delta_P = abs(Ps - Pt)
                st.write(f"**|Ps - Pt|** = |{Ps} - {Pt}| = **{delta_P:.3f} MPa**")
                
                # Si delta_P = 0, pas de cisaillement
                if delta_P == 0:
                    st.success(f" **{nom_cas} : PAS DE CISAILLEMENT** (Ps = Pt)")
                    resultats_verification[nom_cas] = {
                        'Ps': Ps, 'Pt': Pt, 'delta_P': delta_P,
                        'tau_retenue': 0.0, 'resultat_verification': 'ACCEPTÉ - Pas de cisaillement',
                        'formule_utilisee': 'Aucune (Ps = Pt)'
                    }
                    continue
                
                # 1. FORMULE 1 - Calcul conservatif
                tau_formule1 = (1 / (4 * mu)) * (D_o / h) * delta_P
                st.write(f"**Formule 1 :** τ₁ = {tau_formule1:.3f} MPa")
                
                # 2. VÉRIFICATION CONDITION POUR FORMULE 2
                utiliser_formule2 = delta_P > condition_limite
                
                if utiliser_formule2:
                    # 3. FORMULE 2 - Calcul plus précis
                    tau_formule2 = (1 / (4 * mu)) * (1 / h) * (4 * Ap / Cp) * delta_P
                    st.write(f"**Formule 2 :** τ₂ = {tau_formule2:.3f} MPa")
                    tau_retenue = tau_formule2
                    formule_utilisee = "Formule 2 (plus précise)"
                    st.info(f"→ **Condition remplie** : Utilisation formule 2")
                else:
                    tau_retenue = tau_formule1
                    formule_utilisee = "Formule 1 (conservatif)"
                    st.warning(f"→ **Condition non remplie** : Utilisation formule 1")
                
                # 4. CRITÈRE D'ACCEPTATION
                if tau_retenue <= limite_admissible:
                    st.success(f" **{nom_cas} ACCEPTÉ** : τ = {tau_retenue:.3f} MPa ≤ {limite_admissible:.1f} MPa")
                    resultat_verification = "ACCEPTÉ"
                else:
                    st.error(f" **{nom_cas} REFUSÉ** : τ = {tau_retenue:.3f} MPa > {limite_admissible:.1f} MPa")
                    resultat_verification = "REFUSÉ"
                
                # Stockage des résultats de ce cas
                resultats_verification[nom_cas] = {
                    'Ps': Ps, 'Pt': Pt, 'delta_P': delta_P,
                    'tau_formule1': tau_formule1,
                    'utiliser_formule2': utiliser_formule2,
                    'tau_retenue': tau_retenue,
                    'formule_utilisee': formule_utilisee,
                    'resultat_verification': resultat_verification
                }
                
                if utiliser_formule2:
                    resultats_verification[nom_cas]['tau_formule2'] = tau_formule2
                
                st.markdown("---")
            
            # 5. RÉSUMÉ FINAL POUR TOUS LES CAS
            st.markdown("##  Résumé final de la vérification UHX-12.5.9")
            
            # Tableau récapitulatif
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.markdown("###  Cas 1")
                cas1_result = resultats_verification['Cas 1']
                st.write(f"**Pressions :** Pt={cas1_result['Pt']}, Ps={cas1_result['Ps']}")
                st.write(f"**|Ps-Pt| :** {cas1_result['delta_P']:.3f} MPa")
                st.write(f"**τ :** {cas1_result['tau_retenue']:.3f} MPa")
                st.write(f"**Formule :** {cas1_result['formule_utilisee']}")
                
                if "ACCEPTÉ" in cas1_result['resultat_verification']:
                    st.success(f" **{cas1_result['resultat_verification']}**")
                else:
                    st.error(f" **{cas1_result['resultat_verification']}**")
            
            with col2:
                st.markdown("###  Cas 2")
                cas2_result = resultats_verification['Cas 2']
                st.write(f"**Pressions :** Pt={cas2_result['Pt']}, Ps={cas2_result['Ps']}")
                st.write(f"**|Ps-Pt| :** {cas2_result['delta_P']:.3f} MPa")
                st.write(f"**τ :** {cas2_result['tau_retenue']:.3f} MPa")
                st.write(f"**Formule :** {cas2_result['formule_utilisee']}")
                
                if "ACCEPTÉ" in cas2_result['resultat_verification']:
                    st.success(f" **{cas2_result['resultat_verification']}**")
                else:
                    st.error(f" **{cas2_result['resultat_verification']}**")
            
            with col3:
                st.markdown("### Cas 3")
                cas3_result = resultats_verification['Cas 3']
                st.write(f"**Pressions :** Pt={cas3_result['Pt']}, Ps={cas3_result['Ps']}")
                st.write(f"**|Ps-Pt| :** {cas3_result['delta_P']:.3f} MPa")
                st.write(f"**τ :** {cas3_result['tau_retenue']:.3f} MPa")
                st.write(f"**Formule :** {cas3_result['formule_utilisee']}")
                
                if "ACCEPTÉ" in cas3_result['resultat_verification']:
                    st.success(f" **{cas3_result['resultat_verification']}**")
                else:
                    st.error(f" **{cas3_result['resultat_verification']}**")
            
            # Détermination du résultat global
            tous_acceptes = all("ACCEPTÉ" in result['resultat_verification'] for result in resultats_verification.values())
            
            if tous_acceptes:
                st.success(" **RÉSULTAT GLOBAL : TOUS LES CAS SONT ACCEPTÉS**")
                resultat_global = "TOUS ACCEPTÉS"
            else:
                st.error(" **RÉSULTAT GLOBAL : AU MOINS UN CAS EST REFUSÉ**")
                resultat_global = "AU MOINS UN REFUSÉ"
            
            # Stockage des résultats complets
            donnees_step9 = {
                'S': S, 'Ap': Ap, 'Cp': Cp,
                'condition_limite': condition_limite,
                'limite_admissible': limite_admissible,
                'resultats_tous_cas': resultats_verification,
                'resultat_global': resultat_global
            }
            
            st.session_state.donnees_etapes_utube[9] = donnees_step9
            st.session_state.coefficients_calcules_utube[9] = {
                'resultats_tous_cas': resultats_verification,
                'resultat_global': resultat_global
            }
            
            st.success(" Étape 9 terminée - Vérification du cisaillement UHX-12.5.9 complétée pour tous les cas")
        
        # Navigation - À la fin de l'étape 9
        st.markdown("---")

        # Récupérer la configuration
        config = donnees_etape2['configuration']

        col1, col2 = st.columns(2)
        with col1:
            if st.button("⬅ Étape 8", key="nav_back_9_utube"):
                st.session_state.etape_actuelle_utube = 8
                st.rerun()

        with col2:
            if 9 in st.session_state.coefficients_calcules_utube:
                # ✅ ROUTAGE SELON CONFIGURATION
                if config == "d":
                    # Solution simple : Bouton de sauvegarde sans complication
                    if st.button(" Sauvegarder ce calcul U-tube", 
                                use_container_width=True, 
                                type="primary"):
                        save_current_plaque_utube()
                        st.success("**Calcul U-tube terminé et sauvegardé !**")

                    st.markdown("---") 

                    # Statistiques de sauvegarde
                    total_plaques = len(st.session_state.get('project_plaques', []))
                    st.info(f"Total de plaques calculées : {total_plaques}")

                    # Boutons d'action
                    col1, col2 = st.columns(2)

                    with col1:
                        if st.button("Nouvelle plaque U-tube", use_container_width=True, type="primary"):
                            add_new_plaque_utube()

                    with col2:
                        if st.button("Voir le résumé", use_container_width=True):
                            st.session_state.app_state = 'project_summary'
                            st.rerun()
                    

                        # Optionnel : Retour au début ou affichage des résultats finaux
                        with st.expander(" Résumé du calcul terminé"):
                            st.write("**Configuration :** d")
                            st.write("**Étapes complétées :** 1 à 9")
                            st.write("**Vérifications effectuées :**")
                            st.write("-  Paramètres géométriques")
                            st.write("-  Rapports de diamètres et moments MTS")
                            st.write("-  Coefficients E*/E et ν*")
                            st.write("-  Rapport K et coefficient F (étape 5)")
                            st.write("-  Étapes 6, 7, 8")
                            st.write("-  Vérification cisaillement UHX-12.5.9")
                            st.write("-  Pas de vérification viroles/calandres (non applicable)")
                else:
                    # Configurations a, b, c, e, f : Continuer vers l'étape 10
                    if st.button("Étape 10 ➡", key="nav_next_9_utube"):
                        st.session_state.etape_actuelle_utube = 10
                        st.rerun()
            else:
                if config == "d":
                    st.button(" Calcul terminé", disabled=True, help="Complétez d'abord la vérification")
                else:
                    st.button("Étape 10 ➡", disabled=True, help="Complétez d'abord la vérification")


    elif st.session_state.etape_actuelle_utube == 10:
        st.markdown("## Étape 10 : Vérification des contraintes virole/calandre UHX-12.5.10")
        st.markdown(f"**Configuration choisie :** {st.session_state.configuration_choisie_utube}")
        
        # Vérifier que les étapes précédentes sont complétées
        etapes_requises = [1, 2, 3, 4, 5, 7]
        for etape in etapes_requises:
            if etape not in st.session_state.coefficients_calcules_utube:
                st.error(f" Veuillez d'abord compléter l'étape {etape} avant de continuer.")
                return
        
        # Récupération des données des étapes précédentes
        donnees_etape1 = st.session_state.donnees_etapes_utube[1]
        donnees_etape2 = st.session_state.donnees_etapes_utube[2]
        donnees_etape3 = st.session_state.donnees_etapes_utube[3]
        donnees_etape4 = st.session_state.donnees_etapes_utube[4]
        donnees_etape7 = st.session_state.donnees_etapes_utube[7]
        coeffs_etape1 = st.session_state.coefficients_calcules_utube[1]
        coeffs_etape3 = st.session_state.coefficients_calcules_utube[3]
        coeffs_etape4 = st.session_state.coefficients_calcules_utube[4]
        
        # Extraction de la configuration
        config = donnees_etape2['configuration']
        
        # Vérification que la configuration n'est pas 'd'
        if config == "d":
            st.error("**Erreur :** La configuration d se termine à l'étape 9. Cette étape n'est pas applicable.")
            return
        
        # Récupération des paramètres communs
        Do = coeffs_etape1['D_o']  # Diamètre équivalent
        h = donnees_etape1['h']  # Épaisseur plaque
        E_plaque = donnees_etape1['E']  # Module Young plaque
        E_star_sur_E = coeffs_etape3['E_star_sur_E']  # Rapport E*/E
        E_star = E_plaque * E_star_sur_E  # E*
        nu_star = coeffs_etape3['nu_star']  # ν*
        resultats_cas_etape2 = donnees_etape2['resultats_cas']  # 3 cas de charge
        
        # ✅ RÉCUPÉRATION DES MOMENTS Mp DE L'ÉTAPE 7
        resultats_step7 = donnees_etape7['resultats_step7']
        moments_Mp = {}
        
        for cas in ['Cas 1', 'Cas 2', 'Cas 3']:
            moments_Mp[cas] = resultats_step7[cas]['Mp']
        
        st.info(f"**Paramètres récupérés :**")
        st.write(f"• **Configuration :** {config}")
        st.write(f"• **Do** = {Do:.1f} mm (diamètre équivalent)")
        st.write(f"• **h** = {h} mm (épaisseur plaque)")
        st.write(f"• **E*** = {E_star:.0f} MPa")
        st.write(f"• **ν*** = {nu_star:.4f}")
        
        # Affichage des cas de charge avec moments récupérés
        st.markdown("### Cas de charge et moments Mp (étape 7)")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            cas1_data = resultats_cas_etape2['Cas 1']
            st.markdown("** Cas 1**")
            st.write(f"Pt = {cas1_data['Pt']} MPa")
            st.write(f"Ps = {cas1_data['Ps']} MPa")
            st.write(f"**Mp = {moments_Mp['Cas 1']:.2f} N⋅mm/mm**")
        
        with col2:
            cas2_data = resultats_cas_etape2['Cas 2']
            st.markdown("** Cas 2**")
            st.write(f"Pt = {cas2_data['Pt']} MPa")
            st.write(f"Ps = {cas2_data['Ps']} MPa")
            st.write(f"**Mp = {moments_Mp['Cas 2']:.2f} N⋅mm/mm**")
        
        with col3:
            cas3_data = resultats_cas_etape2['Cas 3']
            st.markdown("** Cas 3**")
            st.write(f"Pt = {cas3_data['Pt']} MPa")
            st.write(f"Ps = {cas3_data['Ps']} MPa")
            st.write(f"**Mp = {moments_Mp['Cas 3']:.2f} N⋅mm/mm**")
        
        # Détermination du type d'élément et récupération des coefficients
        if config in ["a", "b", "c"]:
            # Configurations virole
            if 'virole' not in coeffs_etape4:
                st.error(" **Erreur :** Coefficients de virole manquants de l'étape 4")
                return
            
            virole_coeffs = coeffs_etape4['calandre']
            beta_s = virole_coeffs['beta_s']
            delta_s = virole_coeffs['delta_s']
            k_s = virole_coeffs['k_s']
            t_s = virole_coeffs['ts']
            D_s = donnees_etape2.get('Ds', 0)
            
            st.markdown("### Coefficients de calandre récupérés")
            st.write(f"• βs = {beta_s:.6f} mm⁻¹")
            st.write(f"• δs = {delta_s:.6f} mm²/N")
            st.write(f"• ks = {k_s:.2f} N⋅mm")
            st.write(f"• ts = {t_s} mm")
            st.write(f"• Ds = {D_s} mm")
            
            type_element = "calandre"
            element_name = "Calandre"
            
        elif config in ["e", "f"]:
            # Configurations calandre
            if 'calandre' not in coeffs_etape4:
                st.error(" **Erreur :** Coefficients de calandre manquants de l'étape 4")
                return
            
            calandre_coeffs = coeffs_etape4['virole']
            beta_c = calandre_coeffs['beta_c']
            delta_c = calandre_coeffs['delta_c']
            k_c = calandre_coeffs['k_c']
            t_c = calandre_coeffs['tc']
            D_c = donnees_etape2.get('Dc', 0)
            
            st.markdown("### Coefficients de virole récupérés")
            st.write(f"• βc = {beta_c:.6f} mm⁻¹")
            st.write(f"• δc = {delta_c:.6f} mm²/N")
            st.write(f"• kc = {k_c:.2f} N⋅mm")
            st.write(f"• tc = {t_c} mm")
            st.write(f"• Dc = {D_c} mm")
            
            type_element = "virole"
            element_name = "virole"
        
        # Affichage des formules selon la configuration
        with st.expander(" Formules UHX-12.5.10 selon la configuration"):
            if config in ["a", "b", "c"]:
                st.markdown("### Contraintes dans la calandre (configurations a, b, c)")
                st.latex(r"\sigma_{s,m} = \frac{D_s^2}{4t_s(D_s + t_s)} P_s")
                st.latex(r"\sigma_{s,b} = \frac{6}{t_s^2} k_s \left[ \beta_s \delta_s P_s + 6\frac{1-\nu^*}{E^*} \frac{D_o}{h^3} \left(1 + \frac{h\beta_s}{2}\right) \left(M_p + \frac{D_o^2}{32}(P_s - P_t)\right) \right]")
                st.latex(r"\sigma_s = |\sigma_{s,m}| + |\sigma_{s,b}|")
                st.markdown("### Critère d'acceptation CALANDRE")
                st.latex(r"\sigma_s \leq 1.5 \times S_s")
                
            elif config in ["e", "f"]:
                st.markdown("### Contraintes dans la virole (configurations e, f)")
                st.latex(r"\sigma_{c,m} = \frac{D_c^2}{4t_c(D_c + t_c)} P_t")
                st.latex(r"\sigma_{c,b} = \frac{6}{t_c^2} k_c \left[ \beta_c \delta_c P_t - 6\frac{1-\nu^*}{E^*} \frac{D_o}{h^3} \left(1 + \frac{h\beta_c}{2}\right) \left(M_p + \frac{D_o^2}{32}(P_s - P_t)\right) \right]")
                st.latex(r"\sigma_c = |\sigma_{c,m}| + |\sigma_{c,b}|")
                st.markdown("### Critère d'acceptation VIROLE")
                st.latex(r"\sigma_c \leq 1.5 \times S_c")
            
            st.info("**Si σ ≤ 1.5S :** Calcul terminé  | **Si σ > 1.5S :** Continuer vers étape 11 ")
        
        # ✅ SAISIE DE LA CONTRAINTE ADMISSIBLE SPÉCIFIQUE
        st.markdown("###  Contrainte admissible du matériau")
        
        if type_element == "calandre":
            st.markdown("** Contrainte admissible de la calandre**")
            S_element = st.number_input(
                "Contrainte admissible Ss de la calandre (MPa)",
                value=138.0,
                min_value=1.0,
                max_value=1000.0,
                help="Contrainte admissible Ss du matériau de la virole selon ASME",
                key="Ss_calandre_utube_step10"
            )
            contrainte_name = "Ss (calandre)"
            
        elif type_element == "virole":
            st.markdown("** Contrainte admissible de la virole**")
            S_element = st.number_input(
                "Contrainte admissible Sc de la virole (MPa)",
                value=138.0,
                min_value=1.0,
                max_value=1000.0,
                help="Contrainte admissible Sc du matériau de la virole selon ASME",
                key="Sc_virole_utube_step10"
            )
            contrainte_name = "Sc (virole)"
        
        limite_admissible = 1.5 * S_element
        st.info(f"**Limite d'acceptation {element_name} :** σ ≤ 1.5 × {contrainte_name} = 1.5 × {S_element} = **{limite_admissible:.1f} MPa**")
        
        # Calculs pour tous les cas
        if st.button(" Calculer les contraintes pour tous les cas", key="calc_contraintes_step10"):
            st.markdown(f"### Calculs des contraintes {element_name.upper()} UHX-12.5.10")
            
            resultats_verification = {}
            
            # BOUCLE SUR LES 3 CAS DE CHARGE
            for nom_cas, data_cas in resultats_cas_etape2.items():
                st.markdown(f"## {nom_cas} - {data_cas['description']}")
                
                Pt = data_cas['Pt']
                Ps = data_cas['Ps']
                Mp = moments_Mp[nom_cas]
                
                st.write(f"**Pressions :** Pt = {Pt} MPa, Ps = {Ps} MPa")
                st.write(f"**Moment (étape 7) :** Mp = {Mp:.2f} N⋅mm/mm")
                
                if config in ["a", "b", "c"]:
                    # CALCUL CONTRAINTES VIROLE
                    st.markdown("#### Calcul contraintes VIROLE")
                    
                    # 1. Contrainte circonférentielle
                    sigma_s_m = (D_s**2) / (4 * t_s * (D_s + t_s)) * Ps
                    st.write(f"**σs,m** = Ds²/(4ts(Ds+ts)) × Ps")
                    st.write(f"**σs,m** = {D_s}²/(4×{t_s}×({D_s}+{t_s})) × {Ps} = **{sigma_s_m:.3f} MPa**")
                    
                    # 2. Contrainte de flexion
                    terme1 = beta_s * delta_s * Ps
                    terme2 = 6 * (1 - nu_star) / E_star
                    terme3 = Do / (h**3)
                    terme4 = (1 + h * beta_s / 2)
                    terme5 = Mp + (Do**2) / 32 * (Ps - Pt)
                    
                    sigma_s_b = (6 / (t_s**2)) * k_s * (terme1 + terme2 * terme3 * terme4 * terme5)
                    
                    st.write(f"**σs,b** = (6/ts²) × ks × [βs×δs×Ps + 6(1-ν*)/E* × Do/h³ × (1+hβs/2) × (Mp + Do²/32×(Ps-Pt))]")
                    st.write(f"**Détail du calcul :**")
                    st.write(f"• Terme 1 : βs×δs×Ps = {beta_s:.6f}×{delta_s:.6f}×{Ps} = {terme1:.6f}")
                    st.write(f"• Terme 2 : 6(1-ν*)/E* = 6×(1-{nu_star:.4f})/{E_star:.0f} = {terme2:.8f}")
                    st.write(f"• Terme 3 : Do/h³ = {Do:.1f}/{h}³ = {terme3:.6f}")
                    st.write(f"• Terme 4 : (1+hβs/2) = (1+{h}×{beta_s:.6f}/2) = {terme4:.6f}")
                    st.write(f"• Terme 5 : Mp + Do²/32×(Ps-Pt) = {Mp:.2f} + {Do:.1f}²/32×({Ps}-{Pt}) = {terme5:.2f}")
                    st.write(f"**σs,b = {sigma_s_b:.3f} MPa**")
                    
                    # 3. Contrainte totale
                    sigma_total = abs(sigma_s_m) + abs(sigma_s_b)
                    st.write(f"**σs** = |σs,m| + |σs,b| = |{sigma_s_m:.3f}| + |{sigma_s_b:.3f}| = **{sigma_total:.3f} MPa**")
                    
                    # Stockage pour ce cas
                    resultats_verification[nom_cas] = {
                        'Pt': Pt, 'Ps': Ps, 'Mp': Mp,
                        'sigma_m': sigma_s_m, 'sigma_b': sigma_s_b, 'sigma_total': sigma_total,
                        'type': 'calandre', 'contrainte_admissible': S_element
                    }
                    
                elif config in ["e", "f"]:
                    # CALCUL CONTRAINTES CALANDRE
                    st.markdown("####  Calcul contraintes VIROLE")
                    
                    # 1. Contrainte circonférentielle
                    sigma_c_m = (D_c**2) / (4 * t_c * (D_c + t_c)) * Pt
                    st.write(f"**σc,m** = Dc²/(4tc(Dc+tc)) × Pt")
                    st.write(f"**σc,m** = {D_c}²/(4×{t_c}×({D_c}+{t_c})) × {Pt} = **{sigma_c_m:.3f} MPa**")
                    
                    # 2. Contrainte de flexion (ATTENTION AU SIGNE NÉGATIF)
                    terme1 = beta_c * delta_c * Pt
                    terme2 = 6 * (1 - nu_star) / E_star
                    terme3 = Do / (h**3)
                    terme4 = (1 + h * beta_c / 2)
                    terme5 = Mp + (Do**2) / 32 * (Ps - Pt)
                    
                    sigma_c_b = (6 / (t_c**2)) * k_c * (terme1 - terme2 * terme3 * terme4 * terme5)  # SIGNE NÉGATIF
                    
                    st.write(f"**σc,b** = (6/tc²) × kc × [βc×δc×Pt - 6(1-ν*)/E* × Do/h³ × (1+hβc/2) × (Mp + Do²/32×(Ps-Pt))]")
                    st.write(f"**Détail du calcul :**")
                    st.write(f"• Terme 1 : βc×δc×Pt = {beta_c:.6f}×{delta_c:.6f}×{Pt} = {terme1:.6f}")
                    st.write(f"• Terme 2 : 6(1-ν*)/E* = 6×(1-{nu_star:.4f})/{E_star:.0f} = {terme2:.8f}")
                    st.write(f"• Terme 3 : Do/h³ = {Do:.1f}/{h}³ = {terme3:.6f}")
                    st.write(f"• Terme 4 : (1+hβc/2) = (1+{h}×{beta_c:.6f}/2) = {terme4:.6f}")
                    st.write(f"• Terme 5 : Mp + Do²/32×(Ps-Pt) = {Mp:.2f} + {Do:.1f}²/32×({Ps}-{Pt}) = {terme5:.2f}")
                    st.write(f"**σc,b = {sigma_c_b:.3f} MPa**")
                    
                    # 3. Contrainte totale
                    sigma_total = abs(sigma_c_m) + abs(sigma_c_b)
                    st.write(f"**σc** = |σc,m| + |σc,b| = |{sigma_c_m:.3f}| + |{sigma_c_b:.3f}| = **{sigma_total:.3f} MPa**")
                    
                    # Stockage pour ce cas
                    resultats_verification[nom_cas] = {
                        'Pt': Pt, 'Ps': Ps, 'Mp': Mp,
                        'sigma_m': sigma_c_m, 'sigma_b': sigma_c_b, 'sigma_total': sigma_total,
                        'type': 'virole', 'contrainte_admissible': S_element
                    }
                
                # 4. VÉRIFICATION CRITÈRE
                if sigma_total <= limite_admissible:
                    st.success(f" **{nom_cas} ACCEPTÉ** : σ = {sigma_total:.3f} MPa ≤ 1.5×{contrainte_name} = {limite_admissible:.1f} MPa")
                    resultats_verification[nom_cas]['resultat_verification'] = "ACCEPTÉ"
                else:
                    st.error(f" **{nom_cas} REFUSÉ** : σ = {sigma_total:.3f} MPa > 1.5×{contrainte_name} = {limite_admissible:.1f} MPa")
                    resultats_verification[nom_cas]['resultat_verification'] = "REFUSÉ"
                
                st.markdown("---")
            
            # 5. RÉSUMÉ FINAL
            st.markdown(f"##  Résumé final - Vérification {element_name.upper()} UHX-12.5.10")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.markdown("### Cas 1")
                cas1_result = resultats_verification['Cas 1']
                st.write(f"**Pressions :** Pt={cas1_result['Pt']}, Ps={cas1_result['Ps']}")
                st.write(f"**Mp :** {cas1_result['Mp']:.2f} N⋅mm/mm")
                st.write(f"**σ total :** {cas1_result['sigma_total']:.3f} MPa")
                st.write(f"**Limite :** {limite_admissible:.1f} MPa")
                
                if "ACCEPTÉ" in cas1_result['resultat_verification']:
                    st.success(f"**{cas1_result['resultat_verification']}**")
                else:
                    st.error(f"**{cas1_result['resultat_verification']}**")
            
            with col2:
                st.markdown("### Cas 2")
                cas2_result = resultats_verification['Cas 2']
                st.write(f"**Pressions :** Pt={cas2_result['Pt']}, Ps={cas2_result['Ps']}")
                st.write(f"**Mp :** {cas2_result['Mp']:.2f} N⋅mm/mm")
                st.write(f"**σ total :** {cas2_result['sigma_total']:.3f} MPa")
                st.write(f"**Limite :** {limite_admissible:.1f} MPa")
                
                if "ACCEPTÉ" in cas2_result['resultat_verification']:
                    st.success(f" **{cas2_result['resultat_verification']}**")
                else:
                    st.error(f" **{cas2_result['resultat_verification']}**")
            
            with col3:
                st.markdown("### Cas 3")
                cas3_result = resultats_verification['Cas 3']
                st.write(f"**Pressions :** Pt={cas3_result['Pt']}, Ps={cas3_result['Ps']}")
                st.write(f"**Mp :** {cas3_result['Mp']:.2f} N⋅mm/mm")
                st.write(f"**σ total :** {cas3_result['sigma_total']:.3f} MPa")
                st.write(f"**Limite :** {limite_admissible:.1f} MPa")
                
                if "ACCEPTÉ" in cas3_result['resultat_verification']:
                    st.success(f" **{cas3_result['resultat_verification']}**")
                else:
                    st.error(f" **{cas3_result['resultat_verification']}**")
            
            # Détermination du résultat global
            tous_acceptes = all("ACCEPTÉ" in result['resultat_verification'] for result in resultats_verification.values())
            
            if tous_acceptes:
                st.success(f" **RÉSULTAT GLOBAL : TOUS LES CAS SONT ACCEPTÉS - CALCUL {element_name.upper()} TERMINÉ !**")
                resultat_global = "TOUS ACCEPTÉS - CALCUL TERMINÉ"
            else:
                st.error(f" **RÉSULTAT GLOBAL : AU MOINS UN CAS EST REFUSÉ - CONTINUER VERS ÉTAPE 11**")
                resultat_global = "AU MOINS UN REFUSÉ - CONTINUER"
            
            # Stockage des résultats
            donnees_step10 = {
                'S_element': S_element, 'contrainte_name': contrainte_name,
                'limite_admissible': limite_admissible,
                'configuration': config, 'type_element': type_element,
                'moments_Mp': moments_Mp,
                'resultats_tous_cas': resultats_verification,
                'resultat_global': resultat_global
            }
            
            st.session_state.donnees_etapes_utube[10] = donnees_step10
            st.session_state.coefficients_calcules_utube[10] = {
                'resultats_tous_cas': resultats_verification,
                'resultat_global': resultat_global,
                'tous_acceptes': tous_acceptes
            }
            
            st.success(f"Étape 10 terminée - Vérification des contraintes {element_name.upper()} UHX-12.5.10 complétée")
        
        # Navigation
        st.markdown("---")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("⬅ Étape 9", key="nav_back_10_utube"):
                st.session_state.etape_actuelle_utube = 9
                st.rerun()
        
        with col2:
            if 10 in st.session_state.coefficients_calcules_utube:
                # Solution simple : Bouton de sauvegarde sans complication
                if st.button("Sauvegarder ce calcul U-tube", 
                            use_container_width=True, 
                            type="primary"):
                    save_current_plaque_utube()
                    st.success("**Calcul U-tube terminé et sauvegardé !**")

                st.markdown("---") 

                # Statistiques de sauvegarde
                total_plaques = len(st.session_state.get('project_plaques', []))
                st.info(f"Total de plaques calculées : {total_plaques}")

                # Boutons d'action
                col1, col2 = st.columns(2)

                with col1:
                    if st.button("Nouvelle plaque U-tube", use_container_width=True, type="primary"):
                        add_new_plaque_utube()

                with col2:
                    if st.button("Voir le résumé", use_container_width=True):
                        st.session_state.app_state = 'project_summary'
                        st.rerun()
            else:
                st.button("Calculer d'abord", disabled=True, help="Effectuez d'abord les calculs de contraintes")


    elif st.session_state.etape_actuelle_utube == 11:
        st.markdown("## Étape 11 : Reconsidération du design selon UHX-12.5.11")
        st.markdown("""
        <div style="border-left:4px solid #F39C12;padding:0 1em;">
        <b>La norme impose une reconsidération du design :</b><br>
        <ul>
        <li><b>Option 1</b>&nbsp;: Augmenter l'épaisseur de plaque tubulaire <b>h</b> et recommencer à l'étape 1.</li>
        <li><b>Option 2</b>&nbsp;: Augmenter l'épaisseur de virole <b>ts</b> (si σ > 1.5·Ss) ou de calandre <b>tc</b> (si σ > 1.5·Sc) selon la configuration, puis recommencer à l'étape 1.</li>
        <li><b>Option 3</b>&nbsp;: Utiliser une combinaison des deux options ci-dessus.</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
        
        # Récupération de la configuration et du résultat de l'étape 10
        config = st.session_state.configuration_choisie_utube
        resultats_step10 = st.session_state.donnees_etapes_utube.get(10, {})
        resultats_cas = resultats_step10.get('resultats_tous_cas', {})

        # Affichage du diagnostic
        st.markdown("### Diagnostic sur les épaisseurs à reconsidérer")
        epaisseurs_a_augmenter = []
        if config in ["a", "b", "c"]:
            for cas, data in resultats_cas.items():
                if data['sigma_total'] > 1.5 * data['contrainte_admissible']:
                    epaisseurs_a_augmenter.append("ts (épaisseur virole)")
                    break
        if config in ["e", "f"]:
            for cas, data in resultats_cas.items():
                if data['sigma_total'] > 1.5 * data['contrainte_admissible']:
                    epaisseurs_a_augmenter.append("tc (épaisseur calandre)")
                    break

        st.info(f"Épaisseurs à reconsidérer : {', '.join(set(epaisseurs_a_augmenter)) if epaisseurs_a_augmenter else 'Aucune (vérifiez les résultats précédents)'}")
        
        # Choix de l'option
        option = st.radio(
            "Choisissez une option de reconsidération du design :",
            [
                "Option 1 : Augmenter l'épaisseur de plaque tubulaire h",
                "Option 2 : Augmenter l'épaisseur de virole (ts) ou calandre (tc)",
                "Option 3 : Augmenter les deux (h et ts/tc)"
            ],
            key="option_reconsid_utube_11"
        )

        st.markdown("#### Saisissez la/les nouvelle(s) épaisseur(s) souhaitée(s) :")
        nouvelle_h = None
        nouvelle_ts = None
        nouvelle_tc = None

        if "Option 1" in option or "Option 3" in option:
            nouvelle_h = st.number_input(
                "Nouvelle épaisseur de plaque tubulaire h (mm)",
                min_value=1.0,
                value=st.session_state.donnees_etapes_utube[1]['h'],
                help="Saisir la nouvelle épaisseur de plaque tubulaire"
            )
        if ("Option 2" in option or "Option 3" in option):
            if config in ["a", "b", "c"]:
                nouvelle_ts = st.number_input(
                    "Nouvelle épaisseur de virole ts (mm)",
                    min_value=1.0,
                    value=st.session_state.donnees_etapes_utube[2].get('ts', 10.0),
                    help="Saisir la nouvelle épaisseur de virole"
                )
            if config in ["e", "f"]:
                nouvelle_tc = st.number_input(
                    "Nouvelle épaisseur de calandre tc (mm)",
                    min_value=1.0,
                    value=st.session_state.donnees_etapes_utube[2].get('tc', 10.0),
                    help="Saisir la nouvelle épaisseur de calandre"
                )
        
        # Validation et retour à l'étape 1
        if st.button("Appliquer et recommencer le calcul", type="primary"):
            # Met à jour les valeurs dans session_state
            if nouvelle_h:
                st.session_state.donnees_etapes_utube[1]['h'] = nouvelle_h
            if nouvelle_ts:
                st.session_state.donnees_etapes_utube[2]['ts'] = nouvelle_ts
            if nouvelle_tc:
                st.session_state.donnees_etapes_utube[2]['tc'] = nouvelle_tc

            # Réinitialisation des étapes suivantes
            for k in range(2, 12):
                if k in st.session_state.donnees_etapes_utube:
                    del st.session_state.donnees_etapes_utube[k]
                if k in st.session_state.coefficients_calcules_utube:
                    del st.session_state.coefficients_calcules_utube[k]
            st.session_state.etape_actuelle_utube = 1
            st.success("✅ Paramètres mis à jour. Retour à l'étape 1 pour recommencer le calcul avec le nouveau design.")
            st.rerun()

        # Navigation
        st.markdown("---")
        if st.button("⬅ Retour à l'étape 10"):
            st.session_state.etape_actuelle_utube = 10
            st.rerun()





def plaque_fixe_calculation_interface():
    """Interface de calcul pour une plaque spécifique"""
    plaque_name = st.session_state.get('stored_plaque_name', 'Plaque')
    
    st.markdown(f"""
    <div class="step-header">
        <h2>Calcul : {plaque_name}</h2>
        <p><strong>Type :</strong> Plaque tubulaire fixe</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Permettre de modifier le nom
    nouveau_nom = st.text_input(
        "Nom de la plaque",
        value=plaque_name,
        key="nom_plaque_actuelle"
    )
    
    if nouveau_nom != plaque_name:
        st.session_state.stored_plaque_name = nouveau_nom
    
    st.info("⚠️ **Important :** Ce calcul permet de vérifier l'épaisseur de la plaque tubulaire, pas de la calculer.")
    
    # Initialisation des variables de session pour les étapes

    if 'etape_actuelle' not in st.session_state:
        st.session_state.etape_actuelle = 0

    if 'configuration_choisie' not in st.session_state:
        st.session_state.configuration_choisie = None

    if 'donnees_etapes' not in st.session_state:
        st.session_state.donnees_etapes = {}

    if 'coefficients_calcules' not in st.session_state:
        st.session_state.coefficients_calcules = {}

    # Barre de progression

    progress_value = (st.session_state.etape_actuelle + 1) / 12  # 12 = sélection config + 11 étapes

    st.progress(progress_value)
    if st.session_state.etape_actuelle == 0:

        st.markdown("##  Sélection de la Configuration")

        st.markdown("### Choisissez la configuration ")

        configuration = st.selectbox(

            "Sélectionnez votre configuration",

            ["", "Configuration A", "Configuration B", "Configuration C", "Configuration D"],

            help="Référez-vous à la FIG.UHX-13.1 page 288 pour choisir"

        )

        if configuration and st.button("Confirmer la configuration"):
            st.session_state.configuration_choisie = configuration

            st.session_state.etape_actuelle = 1

            st.success(f"{configuration} sélectionnée !")

            st.rerun()




    elif st.session_state.etape_actuelle == 1:

        st.markdown("## Étape 1 : Paramètres Géométriques et Coefficients")

        st.markdown(f"**Configuration choisie :** {st.session_state.configuration_choisie}")

        # Type de soudage des tubes

        st.markdown("### Configuration des tubes")

        type_soudage = st.radio(

            "Choisissez la Configuration des tubes",

            [

                "Tubes traversent entièrement la plaque tubulaire",

                "Tubes soudés à l'arrière de la plaque tubulaire"

            ],

            help="Cette sélection influence les formules de calcul"

        )

        st.markdown("### Dimensions géométriques / propriétés matériaux")

        col1, col2, col3 = st.columns(3)

        with col1:

            h = st.number_input("Épaisseur plaque tubulaire h (mm)",

                                value=116.0, min_value=1.0, max_value=50000.0,

                                help="Épaisseur à vérifier")

            r_o = st.number_input("Rayon rₒ jusqu'au centre du trou le plus extérieur (mm)",

                                value=1332.5, min_value=1.0, max_value=250110.0,

                                help="Voir Fig. UHX-11.1(a)")

            dt = st.number_input("Diamètre extérieur nominal tubes dₜ (mm)",

                                value=30.0, min_value=1.0, max_value=100000.0)

            tt = st.number_input("Épaisseur paroi tubes tₜ (mm)",

                                value=1.5, min_value=0.1, max_value=10000.0)

            p = st.number_input("Pas des tubes p (mm)",

                                value=37.5, min_value=1.0, max_value=10050.0)

            N_t = st.number_input("Nombre de tubes Nₜ",

                                value=4596, min_value=1, max_value=1000000)

        with col2:

            config = st.session_state.configuration_choisie

            if type_soudage == "Tubes soudés à l'arrière de la plaque tubulaire":
                d = st.number_input("Diamètre trou passage tube d (mm)",

                                    value=30.0, min_value=1.0, max_value=1000005.0,

                                    help="Diamètre du trou de passage")

            # Dimensions selon configuration

            if "A" in config:

                Ds = st.number_input("Diamètre intérieur Calendre Ds (mm)",

                                    value=2860.0, min_value=1.0, max_value=500000.0)

                Dc = st.number_input("Diamètre intérieur virole Dc (mm)",

                                    value=2872.0, min_value=1.0, max_value=5000000.0)

                Gs, Gc = Ds, Dc  # Pour config A

            elif "B" in config:

                Ds = st.number_input("Diamètre intérieur calandre Ds (mm)",

                                    value=1.0, min_value=1.0, max_value=500000.0)

                Gc = st.number_input("Diamètre zone réaction joint calandre Gc (mm)",

                                    value=1.0, min_value=1.0, max_value=5000000.0,

                                    help="Voir Appendice 2")

                Gs, Dc = Ds, Gc

            elif "C" in config:

                Ds = st.number_input("Diamètre intérieur calandre Ds (mm)",

                                    value=1.0, min_value=1.0, max_value=500000.0)

                Gc = st.number_input("Diamètre zone réaction joint virole Gc (mm)",

                                    value=1.0, min_value=1.0, max_value=5000000.0)

                Gs, Dc = Ds, Gc

            else:  # Configuration D

                Gs = st.number_input("Diamètre zone réaction joint calandre Gs (mm)",

                                    value=1.0, min_value=1.0, max_value=500000.0)

                Gc = st.number_input("Diamètre zone réaction joint virole Gc (mm)",

                                    value=1.0, min_value=1.0, max_value=500000.0)

                Ds, Dc = Gs, Gc

            # Paramètres supplémentaires

            A_L = st.number_input("Surface zones non tubées AL (mm²)",

                                value=0.0, min_value=0.0, max_value=1000000.0,

                                help="Voir FIG.UHX-11.2 page 279")

            hg = st.number_input("Profondeur gorge cloison hg (mm)",

                                value=0.0, min_value=0.0, max_value=10000.0,

                                help="Voir Fig. UHX-11.1(c)")

            ct = st.number_input("Surépaisseur corrosion ct (mm)",

                                value=1.0, min_value=0.0, max_value=2000.0)

        with col3:

            E = st.number_input("Module élasticité plaque E (MPa)",

                                value=185000.0, min_value=1.0, max_value=50000000.0,

                                help="À température de calcul")

            E_T = st.number_input("Module élasticité tubes Eₜ (MPa)",

                                value=185000.0, min_value=1.0, max_value=50000000.0,

                                help="À température de calcul")

            S = st.number_input("Contrainte admissible plaque S (MPa)",

                                value=115.0, min_value=1.0, max_value=100000.0,

                                help="Voir UG-23")

            S_T = st.number_input("Contrainte admissible tubes Sₜ (MPa)",

                                value=136.0, min_value=1.0, max_value=100000.0,

                                help="Voir UG-23 - Pour tubes soudés diviser par 0.85")

            if type_soudage == "Tubes traversent entièrement la plaque tubulaire":

                ltx = st.number_input("Longueur tube expansé ltx (mm)",

                                    value=50.0, min_value=0.0, max_value=50000.0,

                                    help="0 ≤ ltx ≤ h")

                rho = ltx / h

            else:

                rho = 0.0

                ltx = 0.0

        # Calculs

        if st.button("Calculer les coefficients de l'étape 1"):

            st.markdown("###  Résultats des calculs")

            # 1. Diamètre équivalent Do

            D_o = 2 * r_o + dt

            st.write(f" -  Dₒ = {D_o:.1f} mm")

            # 2. Efficacité ligament cisaillement μ

            mu = (p - dt) / p

            st.write(f" -  μ = {mu:.4f}")

            # 3. Calculs spécifiques selon type de soudage

            if type_soudage == "Tubes traversent entièrement la plaque tubulaire":

                # Diamètre effectif d*

                terme1 = dt - 2 * tt * (E_T / E) * (S_T / S) * rho

                terme2 = dt - 2 * tt

                d_star = max(terme1, terme2)

                st.markdown(f" - d* = {d_star:.2f} mm")

                # Pas effectif p*

                terme_min = min(A_L, 4 * D_o * p)

                denominateur = (1 - (4 * terme_min) / (3.14159 * D_o ** 2)) ** 0.5

                p_star = p / denominateur

                st.write(f" - p* = {p_star:.2f} mm")

                # Efficacité ligament flexion μ*

                mu_star = (p_star - d_star) / p_star

                st.write(f" - μe = {mu_star:.4f}")

                d_calcul = d_star

            else:

                # Tubes soudés à l'arrière - utiliser d au lieu de dt

                d_star = d  # Pas de calcul de d*

                # Pas effectif p* avec d

                terme_min = min(A_L, 4 * D_o * p)

                denominateur = (1 - (4 * terme_min) / (3.14159 * D_o ** 2)) ** 0.5

                p_star = p / denominateur

                st.write(f" - p* = {p_star:.2f} mm")

                # Efficacité ligament flexion μ* avec d

                mu_star = (p_star - d) / p_star

                st.write(f" - μe = {mu_star:.4f}")

                d_calcul = d

            # 4. Profondeur effective gorge

            h_prime_g = max((hg - ct), 0)

            st.write(f" - h'g = {h_prime_g:.1f} mm")

            # 5. Rayon équivalent

            a_o = D_o / 2

            st.write(f" - aₒ = {a_o:.1f} mm")

            # 6. Dimensions radiales selon configuration

            if "A" in config:

                a_s = Ds / 2

                a_c = Dc / 2

                st.write(f" - as = {a_s:.1f} mm")
                st.write(f" - ac = {a_c:.1f} mm")

            elif "B" in config:

                a_s = Ds / 2

                a_c = Gc / 2

                st.write(f" - as = {a_s:.1f} mm")
                st.write(f" - ac = {a_c:.1f} mm")

            elif "C" in config:

                a_s = Ds / 2

                a_c = Gc / 2

                st.write(f" - as = {a_s:.1f} mm")
                st.write(f" - ac = {a_c:.1f} mm")

            else:  # Configuration D

                a_s = Gs / 2

                a_c = Gc / 2

                st.write(f" - as = {a_s:.1f} mm")
                st.write(f" - ac = {a_c:.1f} mm")

            # 7. Rapports dimensionnels

            rho_s = a_s / a_o

            rho_c = a_c / a_o

            st.write(f"  - ρs = {rho_s:.4f}")

            st.write(f"  - ρc = {rho_c:.4f}")

            # 8. Facteurs de perforation

            x_s = 1 - N_t * (dt / (2 * a_o)) ** 2

            x_t = 1 - N_t * ((dt - 2 * tt) / (2 * a_o)) ** 2

            st.write(f"  - xs = {x_s:.4f}")

            st.write(f"  - xt = {x_t:.4f}")

            # Stockage des données

            st.session_state.donnees_etapes[1] = {

                'h': h, 'r_o': r_o, 'dt': dt, 'tt': tt, 'p': p, 'N_t': N_t,

                'E': E, 'E_T': E_T, 'S': S, 'S_T': S_T, 'rho': rho, 'ltx': ltx,

                'A_L': A_L, 'hg': hg, 'ct': ct, 'type_soudage': type_soudage,

                'Ds': Ds if 'Ds' in locals() else 0, 'Dc': Dc if 'Dc' in locals() else 0,

                'Gs': Gs if 'Gs' in locals() else 0, 'Gc': Gc if 'Gc' in locals() else 0,

                'd': d if type_soudage == "Tubes soudés à l'arrière de la plaque tubulaire" else dt

            }

            st.session_state.coefficients_calcules[1] = {

                'D_o': D_o, 'mu': mu, 'd_star': d_star, 'p_star': p_star,

                'mu_star': mu_star, 'h_prime_g': h_prime_g, 'a_o': a_o,

                'a_s': a_s, 'a_c': a_c, 'rho_s': rho_s, 'rho_c': rho_c,

                'x_s': x_s, 'x_t': x_t, 'd_calcul': d_calcul

            }

            st.success(" Étape 1 terminée - Tous les coefficients géométriques calculés")

            with st.expander(" Détails des calculs des coefficients"):
                st.markdown("### 1️ Calculs des coefficients géométriques")

                #  Dₒ (diamètre équivalent)
                st.markdown("####  Dₒ – Diamètre équivalent")
                st.write(f"**Dₒ** = 2 × rₒ + dₜ")
                st.write(f"**Dₒ** = 2 × {r_o} + {dt} = {D_o:.1f} mm")

                # ➤ μ – Efficacité ligament cisaillement
                st.markdown("####  μ – Efficacité du ligament au cisaillement")
                st.write(f"**μ** = (p - dₜ) / p")
                st.write(f"**μ** = ({p} - {dt}) / {p} = {mu:.4f}")

                # ➤ d* – Diamètre effectif
                st.markdown("####  d* – Diamètre effectif")
                if type_soudage == "Tubes traversent entièrement la plaque tubulaire":
                    st.write("**d*** = max(dₜ - 2 × tₜ × (Eₜ / E) × (Sₜ / S) × ρ, dₜ - 2 × tₜ)")
                    st.write(
                        f"**d*** = max({dt} - 2 × {tt} × ({E_T} / {E}) × ({S_T} / {S}) × {rho}, {dt} - 2 × {tt})")
                    st.write(f"**d*** = {d_star:.2f} mm")
                else:
                    st.write(f"**d*** = {d} mm")

                # ➤ p* – Pas effectif
                st.markdown("####  p* – Pas effectif")
                st.write(f"**p*** = p / √[1 - (4 × min(A_L, 4 × Dₒ × p)) / (π × Dₒ²)]")
                st.write(f"**p*** = {p} / √[1 - (4 × min({A_L}, 4 × {D_o} × {p})) / (π × {D_o}²)]")
                st.write(f"**p*** = {p_star:.2f} mm")

                # ➤ μe – Efficacité ligament flexion
                st.markdown("####  μe – Efficacité du ligament à la flexion")
                st.write(f"**μe** = (p* - d*) / p*")
                st.write(f"**μe** = ({p_star:.2f} - {d_star:.2f}) / {p_star:.2f} = {mu_star:.4f}")

                # ➤ h'g – Profondeur effective gorge
                st.markdown("####  h'g – Profondeur effective de la gorge")
                st.write(f"**h'g** = max(hg - ct, 0)")
                st.write(f"**h'g** = max({hg} - {ct}, 0) = {h_prime_g:.1f} mm")

                # ➤ aₒ – Rayon équivalent
                st.markdown("####  aₒ – Rayon équivalent")
                st.write(f"**aₒ** = Dₒ / 2 = {D_o} / 2 = {a_o:.1f} mm")

                # ➤ as et ac – Rayons d’appui côté virole et côté calandre
                st.markdown("####  aₛ et a𝒸 – Rayons d’appui virole et calandre")
                if "A" in config:
                    st.write(f"**aₛ** = Dₛ / 2 = {Ds} / 2 = {a_s:.1f} mm")
                    st.write(f"**a𝒸** = D𝒸 / 2 = {Dc} / 2 = {a_c:.1f} mm")
                elif "B" in config or "C" in config:
                    st.write(f"**aₛ** = Dₛ / 2 = {Ds} / 2 = {a_s:.1f} mm")
                    st.write(f"**a𝒸** = G𝒸 / 2 = {Gc} / 2 = {a_c:.1f} mm")
                else:  # Configuration D
                    st.write(f"**aₛ** = Gₛ / 2 = {Gs} / 2 = {a_s:.1f} mm")
                    st.write(f"**a𝒸** = G𝒸 / 2 = {Gc} / 2 = {a_c:.1f} mm")

                # ➤ ρs et ρc – Coefficients de rayon réduit
                st.markdown("#### ️ ρₛ et ρ𝒸 ")
                st.write(f"**ρₛ** = aₛ / aₒ = {a_s:.1f} / {a_o:.1f} = {rho_s:.4f}")
                st.write(f"**ρ𝒸** = a𝒸 / aₒ = {a_c:.1f} / {a_o:.1f} = {rho_c:.4f}")

                # ➤ xs et xt – Coefficients de réduction de rigidité
                st.markdown("#### ️ xₛ et xₜ ")
                st.write(f"**xₛ** = 1 - Nₜ × (dₜ / (2 × aₒ))²")
                st.write(f"**xₛ** = 1 - {N_t} × ({dt} / (2 × {a_o:.1f}))² = {x_s:.4f}")
                st.write(f"**xₜ** = 1 - Nₜ × ((dₜ - 2 × tₜ) / (2 × aₒ))²")
                st.write(f"**xₜ** = 1 - {N_t} × (({dt} - 2 × {tt}) / (2 × {a_o:.1f}))² = {x_t:.4f}")

        # Vérifications
        if 1 in st.session_state.coefficients_calcules:
            if st.button("Passer à l'étape 2"):
                st.session_state.etape_actuelle = 2
                st.rerun()
            else:
                st.warning(
                        "Veuillez d'abord calculer tous les coefficients de l'étape 1 avant de passer à l'étape 2.")


    elif st.session_state.etape_actuelle == 2:

        st.markdown("## Étape 2 : Calcul des coefficients ")

        st.markdown(f"**Configuration choisie :** {st.session_state.configuration_choisie}")

        # Récupération des données de l'étape 1

        donnees_etape1 = st.session_state.donnees_etapes[1]

        coeffs_etape1 = st.session_state.coefficients_calcules[1]

        config = st.session_state.configuration_choisie

        st.markdown("### Paramètres supplémentaires requis")

        col1, col2, col3 = st.columns(3)

        with col1:

            st.markdown("**Paramètres généraux**")

            L = st.number_input("Longueur tubes L (mm)",

                                value=6000.0, min_value=1.0, max_value=20000000.0,

                                help="Longueur entre faces internes des plaques tubulaires")
            t_s = st.number_input("Épaisseur virole ts (mm)",

                                value=20.0, min_value=1.0, max_value=100000.0)

            E_s = st.number_input("Module élasticité calandre Es (MPa)",

                                value=185000.0, min_value=1.0, max_value=50000000.0)

            # Paramètres calandre (pour toutes configurations sauf D)

            if config != "Configuration D":
                st.markdown("**Paramètres Virole**")

                v_s = st.number_input("Coefficient Poisson calandre νs",

                                    value=0.3, min_value=0.0, max_value=100.0)

        with col2:

            # Paramètres virole (pour configuration A seulement)

            if config == "Configuration A":
                st.markdown("**Paramètres Calendre (Config A)**")

                t_c = st.number_input("Épaisseur virole tc (mm)",

                                    value=14.0, min_value=1.0, max_value=100000.0)

                E_c = st.number_input("Module élasticité virole Ec (MPa)",

                                    value=195000.0, min_value=1.0, max_value=500000000.0)

                v_c = st.number_input("Coefficient Poisson virole νc",

                                    value=0.3, min_value=0.0, max_value=1000.0)

        with col3:

            # Paramètre K_J

            st.markdown("**Coefficient de rigidité joint**")

            K_J = st.number_input("Rigidité joint KJ (N/mm)",

                                value=20000.0, min_value=1.0, max_value=10000000000.0,

                                help="Rigidité du joint d'étanchéité")

        if st.button("Calculer les coefficients de l'étape 2"):

            # Récupération des données nécessaires

            dt = donnees_etape1['dt']

            tt = donnees_etape1['tt']

            E_T = donnees_etape1['E_T']

            N_t = donnees_etape1['N_t']

            h = donnees_etape1['h']

            Ds = donnees_etape1['Ds']

            Dc = donnees_etape1['Dc']

            # Calculs des coefficients K

            K_t = (3.14159 * tt * (dt - tt) * E_T) / L

            K_s = (3.14159 * t_s * (Ds + t_s) * E_s) / L

            K_st = K_s / (N_t * K_t)

            J = 1 / (1 + K_s / K_J)


            # Initialisation des coefficients
            if config == "Configuration D":
                beta_s = k_s = lambda_s = delta_s = 0

                beta_c = k_c = lambda_c = delta_c = 0

            # Calculs pour calandre (configurations A, B, C)

            if config in ["Configuration A", "Configuration B", "Configuration C"]:
                beta_s = ( (12 * (1 - (v_s ** 2))) ** 0.25) / (((Ds + t_s)  * t_s)**0.5)

                k_s = (beta_s * E_s * (t_s ** 3)) / (6 * (1 - (v_s ** 2)))

                lambda_s = (6 * Ds * k_s / h ** 3) * (1 + h * beta_s + (h ** 2 * beta_s ** 2) / 2)

                delta_s = (Ds ** 2 / (4 * E_s * t_s)) * (1 - v_s / 2)

            # Calculs pour virole (configuration A seulement)

            if config == "Configuration A":
                beta_c = ( (12 * (1 - (v_c ** 2))) ** 0.25) / (((Dc + t_c) *t_c)**0.5)

                k_c = ( beta_c *E_c * (t_c ** 3)) / (6 * (1 - (v_c ** 2)))

                lambda_c = (6 * Dc * k_c / h ** 3) * (1 + h * beta_c + (h ** 2 * beta_c ** 2) / 2)

                delta_c = (Dc ** 2 / (4 * E_c * t_c)) * (1 - v_c / 2)

            if config == "Configuration B":
                beta_c = k_c = lambda_c = delta_c = 0

            if config == "Configuration C":
                beta_c = k_c = lambda_c = delta_c = 0    

            # Affichage des résultats concis

            st.markdown("###  Résultats des coefficients")

            col1, col2 = st.columns(2)

            with col1:

                st.write("**Coefficients de rigidité :**")

                st.write(f"• Kt = {K_t:.2e} N/mm")

                st.write(f"• Ks = {K_s:.2e} N/mm")

                st.write(f"• Ks,t = {K_st:.4f}")

                st.write(f"• J = {J:.4f}")

                st.write("**Coefficients calandre :**")

                st.write(f"• βs = {beta_s:.6f} mm⁻¹")

                st.write(f"• ks = {k_s:.2e} N")

                st.write(f"• λs = {lambda_s:.2e} MPa")

                st.write(f"• δs = {delta_s:.2e} mm/MPa")

            with col2:

                st.write("**Coefficients virole :**")

                st.write(f"• βc = {beta_c:.6f} mm⁻¹")

                st.write(f"• kc = {k_c:.2e} N")

                st.write(f"• λc = {lambda_c:.2e} MPa")

                st.write(f"• δc = {delta_c:.2e} mm/MPa")

            # Section : Détails de calcul avec expandeur

            with st.expander(" Détails des calculs des coefficients"):

                st.markdown("### 1️- Calcul des coefficients de rigidité K")

                # Kt (identique pour toutes les configurations)
                st.write(f"**Kt** (rigidité des tubes) = π × tt × (dt - tt) × Et / L")
                st.write(f"**Kt** = {K_t:.2e} N/mm")

                # Ks (pour configurations A, B, C)

                st.write(f"**Ks** (rigidité de la calandre) = π × ts × (Ds + ts) × Es / L")
                st.write(f"**Ks** = {K_s:.2e} N/mm")

                # Ks,t
                st.write(f"**Ks,t** = Ks / (Nt × Kt) = {K_s:.2e} / ({N_t} × {K_t:.2e}) = {K_st:.4f}")

                # J (facteur de répartition)
                st.write("**J** (facteur de répartition) = 1 / (1 + Ks / KJ)")

                st.write(f"**J** = 1 / (1 + {K_s:.2e} / {K_J:.2e}) = {J:.4f}")

                st.write(f"**J** = 1 / (1 + 0 / {K_J:.2e}) = {J:.4f}")

                st.markdown("---")

                st.markdown("### 2- Coefficients β, k, λ et δ selon la configuration")

                if config in ["Configuration A", "Configuration B", "Configuration C"]:
                    st.markdown("** Coefficients calandre (βs, ks, λs, δs)**")

                    # Calculs calandre
                    st.write(f"**βs** = [12(1−νs²)]**0.25 / √[(Ds+ts)×ts]")
                    st.write(f"**βs** = [12(1−{v_s}²)]**0.25 / √[({Ds}+{t_s})×{t_s}] = {beta_s:.6f} mm⁻¹")

                    st.write(f"**ks** =βs* Es × ts³ / [6(1−νs²)]")
                    st.write(f"**ks** = {beta_s}*{E_s} × {t_s}³ / [6(1−{v_s}²)] = {k_s:.2e} N")

                    terme_lambda_s = 1 + h * beta_s + (h ** 2 * beta_s ** 2) / 2
                    st.write(f"**λs** = (6 × Ds × ks / h³) × [1 + h×βs + (h²×βs²)/2]")
                    st.write(
                        f"**λs** = (6 × {Ds} × {k_s:.2e} / {h}³) × [1 + {h} × {beta_s:.6f} + ({h}² × {beta_s:.6f}²) / 2]")
                    st.write(
                        f"**λs** = {6 * Ds * k_s / h ** 3:.2e} × {terme_lambda_s:.6f} = {lambda_s:.2e} MPa")

                    st.write(f"**δs** = Ds² / (4 × Es × ts) × (1 − νs / 2)")
                    st.write(f"**δs** = {Ds}² / (4 × {E_s} × {t_s}) × (1 − {v_s}/2) = {delta_s:.2e} mm/MPa")

                if config == "Configuration A":
                    st.markdown("** Coefficients virole (βc, kc, λc, δc)**")

                    st.write(f"**βc** = [12(1−νc²)]**0.25 / √[(Dc+tc)×tc]")
                    st.write(f"**βc** = [12(1−{v_c}²)]**0.25 / √[({Dc}+{t_c})×{t_c}] = {beta_c:.6f} mm⁻¹")

                    st.write(f"**kc** =βc* Ec × tc³ / [6(1−νc²)]")
                    st.write(f"**kc** = {beta_c}*{E_c} × {t_c}³ / [6(1−{v_c}²)] = {k_c:.2e} N")

                    terme_lambda_c = 1 + h * beta_c + (h ** 2 * beta_c ** 2) / 2
                    st.write(f"**λc** = (6 × Dc × kc / h³) × [1 + h×βc + (h²×βc²)/2]")
                    st.write(
                        f"**λc** = (6 × {Dc} × {k_c:.2e} / {h}³) × [1 + {h} × {beta_c:.6f} + ({h}² × {beta_c:.6f}²)/2]")
                    st.write(
                        f"**λc** = {6 * Dc * k_c / h ** 3:.2e} × {terme_lambda_c:.6f} = {lambda_c:.2e} MPa")

                    st.write(f"**δc** = Dc² / (4 × Ec × tc) × (1 − νc / 2)")
                    st.write(f"**δc** = {Dc}² / (4 × {E_c} × {t_c}) × (1 − {v_c}/2) = {delta_c:.2e} mm/MPa")

                elif config in ["Configuration B", "Configuration C", "Configuration D"]:
                    st.info(
                        f"**{config}** : Les coefficients virole (βc, kc, λc, δc) sont considérés comme nuls.")

                if config == "Configuration D":
                    st.info(
                        "**Configuration D** : Les coefficients calandre (βs, ks, λs, δs) sont considérés comme nuls.")

            # Stockage des données pour l'étape suivante

            st.session_state.donnees_etapes[2] = {

                'L': L, 'K_J': K_J

            }

            # Ajouter les paramètres selon configuration


            st.session_state.donnees_etapes[2].update({

                    't_s': t_s, 'E_s': E_s, 'v_s': v_s

            })

            if config == "Configuration A":
                st.session_state.donnees_etapes[2].update({

                    't_c': t_c, 'E_c': E_c, 'v_c': v_c

                })

            st.session_state.coefficients_calcules[2] = {

                'K_t': K_t, 'K_s': K_s, 'K_st': K_st, 'J': J,

                'beta_s': beta_s, 'k_s': k_s, 'lambda_s': lambda_s, 'delta_s': delta_s,

                'beta_c': beta_c, 'k_c': k_c, 'lambda_c': lambda_c, 'delta_c': delta_c

            }

            st.success(" Étape 2 terminée - Tous les coefficients calculés")

        # Vérification pour passer à l'étape suivante

        if 2 in st.session_state.coefficients_calcules:

            if st.button("Passer à l'étape 3"):
                st.session_state.etape_actuelle = 3

                st.rerun()

        else:

            st.warning(
                " Veuillez d'abord calculer tous les coefficients de l'étape 2 avant de passer à l'étape 3.")

    elif st.session_state.etape_actuelle == 3:
        st.markdown("## Étape 3 : Calcul des coefficients E*/E, ν* et fonctions de Kelvin")
        st.markdown(f"**Configuration choisie :** {st.session_state.configuration_choisie}")

        # Récupération des données des étapes précédentes
        donnees_etape1 = st.session_state.donnees_etapes[1]
        coeffs_etape1 = st.session_state.coefficients_calcules[1]
        donnees_etape2 = st.session_state.donnees_etapes[2]
        coeffs_etape2 = st.session_state.coefficients_calcules[2]

        st.markdown("### Paramètres de disposition des tubes")

        # Choix de la disposition
        disposition = st.radio(
            "Choisissez la disposition des tubes (voir FIG.UHX-12.2 page 280)",
            ["Disposition triangulaire équilatérale", "Disposition carrée"],
            help="Cette sélection influence les coefficients α et β utilisés"
        )

        if st.button("Calculer les coefficients de l'étape 3"):
            import math
            from math import factorial

            # Récupération des données nécessaires
            h = donnees_etape1['h']
            p = donnees_etape1['p']
            dt = donnees_etape1['dt']
            tt = donnees_etape1['tt']
            E_T = donnees_etape1['E_T']
            N_t = donnees_etape1['N_t']
            L = donnees_etape2['L']

            mu_star = coeffs_etape1['mu_star']
            a_o = coeffs_etape1['a_o']

            # 1. Calcul du rapport h/p
            h_sur_p = h / p

            # Affichage des résultats concis
            st.markdown("###  Résultats des coefficients")

            st.write(f"**Rapport h/p** = {h_sur_p:.4f}")
            st.write(f"**μ*** = {mu_star:.4f}")

            # 2. Définition des tableaux de coefficients
            if disposition == "Disposition triangulaire équilatérale":
                # Tableaux pour disposition triangulaire
                coeffs_triangulaire = {
                    0.10: {'alpha': [0.0353, 1.2502, -0.0491, 0.3604, -0.6100],
                        'beta': [-0.0958, 0.6209, -0.8683, 2.1099, -1.6831]},
                    0.15: {'alpha': [0.0353, 1.2502, -0.0491, 0.3604, -0.6100],
                        # Utilise 0.10 si pas disponible
                        'beta': [0.8897, -9.0855, 36.1435, -59.5425, 35.8223]},
                    0.25: {'alpha': [0.0135, 0.9910, 1.0080, -1.0498, 0.0184],
                        'beta': [0.7439, -4.4989, 12.5779, -14.2092, 5.7822]},
                    0.50: {'alpha': [0.0054, 0.5279, 3.0461, -4.3657, 1.9435],
                        'beta': [0.9100, -4.8901, 12.4325, -12.7039, 4.4298]},
                    1.00: {'alpha': [0.0054, 0.5279, 3.0461, -4.3657, 1.9435],  # Utilise 0.50 si pas disponible
                        'beta': [0.9923, -4.8759, 12.3572, -13.7214, 5.7629]},
                    2.00: {'alpha': [-0.0029, 0.2126, 3.9906, -6.1730, 3.4307],
                        'beta': [0.9966, -4.1978, 9.0478, -7.9955, 2.2398]}
                }
            else:
                # Tableaux pour disposition carrée
                coeffs_carre = {
                    0.10: {'alpha': [0.0676, 1.5756, -1.2119, 1.7715, -1.2628],
                        'beta': [0.0723, 0.8074, -0.5880, 0.8807, -0.6546]},
                    0.25: {'alpha': [0.0250, 1.9251, -3.5230, 6.9830, -5.0017],
                        'beta': [0.0405, 0.8263, -0.9702, 2.0486, -1.4728]},
                    0.50: {'alpha': [0.0394, 1.3024, -1.1041, 2.8714, -2.3994],
                        'beta': [0.0364, 0.6580, -0.4707, 1.2937, -1.0373]},
                    2.00: {'alpha': [0.0372, 1.0314, -0.6402, 2.6201, -2.1929],
                        'beta': [0.0298, 0.5307, -0.3003, 1.0244, -0.8593]}
                }

            # 3. Sélection des coefficients selon h/p
            if disposition == "Disposition triangulaire équilatérale":
                coeffs_table = coeffs_triangulaire
            else:
                coeffs_table = coeffs_carre

            # Détermination des coefficients à utiliser
            if h_sur_p <= 0.10:
                coeffs_utilises = coeffs_table[0.10]
                h_p_utilise = 0.10
            elif h_sur_p <= 0.15 and disposition == "Disposition triangulaire équilatérale":
                coeffs_utilises = coeffs_table[0.15]
                h_p_utilise = 0.15
            elif h_sur_p <= 0.25:
                coeffs_utilises = coeffs_table[0.25]
                h_p_utilise = 0.25
            elif h_sur_p <= 0.50:
                coeffs_utilises = coeffs_table[0.50]
                h_p_utilise = 0.50
            elif h_sur_p <= 1.00 and disposition == "Disposition triangulaire équilatérale":
                coeffs_utilises = coeffs_table[1.00]
                h_p_utilise = 1.00
            else:  # h_sur_p >= 2.00
                coeffs_utilises = coeffs_table[2.00]
                h_p_utilise = 2.00

            # Vérification de la validité de μ*
            if 0.1 <= mu_star <= 0.6:
                # 4. Calcul de E*/E
                alphas = coeffs_utilises['alpha']
                E_star_sur_E = (alphas[0] +
                                alphas[1] * mu_star +
                                alphas[2] * mu_star ** 2 +
                                alphas[3] * mu_star ** 3 +
                                alphas[4] * mu_star ** 4)

                # 5. Calcul de ν*
                betas = coeffs_utilises['beta']
                nu_star = (betas[0] +
                        betas[1] * mu_star +
                        betas[2] * mu_star ** 2 +
                        betas[3] * mu_star ** 3 +
                        betas[4] * mu_star ** 4)

                st.write(f"**E*/E** = {E_star_sur_E:.4f}")
                st.write(f"**ν*** = {nu_star:.4f}")

                # 6. Calcul de Xa
                E_e = E_star_sur_E * donnees_etape1['E']  # E* = (E*/E) * E

                numerateur = 24 * (1 - (nu_star ** 2)) * N_t * E_T * tt * (dt - tt)*(a_o ** 2)
                denominateur =  E_e * L * (h ** 3)
                X_a = (numerateur / denominateur) ** 0.25

                st.write(f"**Ee** = {E_e:.2e} MPa")
                st.write(f"**Xa** = {X_a:.6f}")

                # 7. Calcul des fonctions de Kelvin
                m = int(4 + X_a / 2 + 0.5)  # Arrondi à l'entier le plus proche


                # Fonctions pour calculer les sommes de Kelvin
                def ber(x, m_val):
                    result = 0
                    for n in range(m_val):
                        terme = ((-1) ** n) * ((x / 2) ** (4 * n)) / ((factorial(2 * n)) ** 2)
                        result += terme
                    return result


                def bei(x, m_val):
                    result = 0
                    for n in range(1, m_val + 1):
                        terme = ((-1) ** (n - 1)) * ((x / 2) ** (4 * n - 2)) / ((factorial(2 * n - 1)) ** 2)
                        result += terme
                    return result


                def ber_prime(x, m_val):
                    result = 0
                    for n in range(1, m_val + 1):
                        terme = ((-1) ** n) * (2 * n) * ((x / 2) ** (4 * n - 1)) / (factorial(2 * n) ** 2)
                        result += terme
                    return result


                def bei_prime(x, m_val):
                    result = 0
                    for n in range(1, m_val + 1):
                        terme = ((-1) ** (n - 1)) * (2 * n - 1) * ((x / 2) ** (4 * n - 3)) / (
                                    (factorial(2 * n - 1)) ** 2)
                        result += terme
                    return result


                # Calcul des fonctions de Kelvin pour X_a
                ber_Xa = ber(X_a, m)
                bei_Xa = bei(X_a, m)
                ber_prime_Xa = ber_prime(X_a, m)
                bei_prime_Xa = bei_prime(X_a, m)

                # Calcul des fonctions ψ
                psi1_Xa = bei_Xa + ((1 - nu_star) / X_a) * ber_prime_Xa
                psi2_Xa = ber_Xa - ((1 - nu_star) / X_a) * bei_prime_Xa

                # Calcul des coefficients Z
                Z_a = (bei_prime_Xa * psi2_Xa) - (ber_prime_Xa * psi1_Xa)
                Z_d = ((ber_Xa * psi2_Xa )+ (bei_Xa * psi1_Xa)) / ((X_a ** 3) * Z_a)
                Z_v = ((ber_prime_Xa * psi2_Xa) + (bei_prime_Xa * psi1_Xa)) / ((X_a ** 2) * Z_a)
                Z_w = ((ber_prime_Xa * ber_Xa) + (bei_prime_Xa * bei_Xa)) / ((X_a ** 2) * Z_a)
                Z_m = ((ber_prime_Xa ** 2) + (bei_prime_Xa ** 2)) / (X_a * Z_a)

                st.write(f"**Za** = {Z_a:.6f}")
                st.write(f"**Zd** = {Z_d:.6f}")
                st.write(f"**Zv** = {Z_v:.6f}")
                st.write(f"**Zw** = {Z_w:.6f}")
                st.write(f"**Zm** = {Z_m:.6f}")

            else:
                st.error(
                    f"️ μ* = {mu_star:.4f} n'est pas dans la plage valide [0.1, 0.6]. Veuillez déterminer E*/E et ν* manuellement.")

                # Permettre la saisie manuelle
                col1, col2 = st.columns(2)
                with col1:
                    E_star_sur_E = st.number_input("E*/E", value=1.0, min_value=0.1, max_value=10.0)
                with col2:
                    nu_star = st.number_input("ν*", value=0.3, min_value=0.0, max_value=0.5)

                if st.button("Continuer avec les valeurs manuelles"):
                    # Continuer avec les calculs comme ci-dessus
                    pass

            # Section détails de calcul avec expandeur
            with st.expander("Détails calcul étape 3"):
                st.markdown("####  Rapport h/p et disposition")
                st.write(f"**h/p** = {h}/{p} = {h_sur_p:.4f}")
                st.write(f"**Disposition choisie :** {disposition}")
                st.write(f"**Coefficients utilisés pour h/p = {h_p_utilise}**")

                st.markdown("####  Calcul de E*/E")
                st.write("**Formule :** E*/E = α₀ + α₁μ* + α₂μ*² + α₃μ*³ + α₄μ*⁴")
                alphas = coeffs_utilises['alpha']
                st.write(f"**Coefficients α :** {alphas}")
                st.write(
                    f"**E*/E** = {alphas[0]} + {alphas[1]}×{mu_star:.4f} + {alphas[2]}×{mu_star:.4f}² + {alphas[3]}×{mu_star:.4f}³ + {alphas[4]}×{mu_star:.4f}⁴")
                if 0.1 <= mu_star <= 0.6:
                    st.write(f"**E*/E** = {E_star_sur_E:.6f}")

                st.markdown("####  Calcul de ν*")
                st.write("**Formule :** ν* = β₀ + β₁μ* + β₂μ*² + β₃μ*³ + β₄μ*⁴")
                betas = coeffs_utilises['beta']
                st.write(f"**Coefficients β :** {betas}")
                st.write(
                    f"**ν*** = {betas[0]} + {betas[1]}×{mu_star:.4f} + {betas[2]}×{mu_star:.4f}² + {betas[3]}×{mu_star:.4f}³ + {betas[4]}×{mu_star:.4f}⁴")
                if 0.1 <= mu_star <= 0.6:
                    st.write(f"**ν*** = {nu_star:.6f}")

                if 0.1 <= mu_star <= 0.6:
                    st.markdown("#### Calcul de Xa")
                    st.write("**Formule :** Xa = [24(1-ν*²)Nt*Et*tt(dt-tt)*a₀²)/(Ee*E*h³)]^(1/4)")
                    st.write(
                        f"**Ee** = (E*/E) × E = {E_star_sur_E:.6f} × {donnees_etape1['E']} = {E_e:.2e} MPa")
                    st.write(
                        f"**Xa** = [{24}×(1-{nu_star:.4f}²)×{N_t}×{E_T}×{tt}×({dt}-{tt}*{a_o}²)/({E_e:.2e}×{L}×{h}³)]^0.25")
                    st.write(f"**Xa** = {X_a:.6f}")

                    st.markdown("#### Fonctions de Kelvin")
                    st.write(f"**m** = 4 + Xa/2 = 4 + {X_a:.4f}/2 = {m}")
                    st.write(f"**ber(Xa)** = {ber_Xa:.6f}")
                    st.write(f"**bei(Xa)** = {bei_Xa:.6f}")
                    st.write(f"**ber'(Xa)** = {ber_prime_Xa:.6f}")
                    st.write(f"**bei'(Xa)** = {bei_prime_Xa:.6f}")

                    st.markdown("####  Fonctions ψ")
                    st.write(
                        f"**ψ₁(Xa)** = bei(Xa) + ((1-ν*)/Xa)×ber'(Xa) = {bei_Xa:.6f} + ((1-{nu_star:.4f})/{X_a:.4f})×{ber_prime_Xa:.6f} = {psi1_Xa:.6f}")
                    st.write(
                        f"**ψ₂(Xa)** = ber(Xa) - ((1-ν*)/Xa)×bei'(Xa) = {ber_Xa:.6f} - ((1-{nu_star:.4f})/{X_a:.4f})×{bei_prime_Xa:.6f} = {psi2_Xa:.6f}")

                    st.markdown("####  Coefficients Z")
                    st.write(
                        f"**Za** = bei'(Xa)×ψ₂(Xa) - ber'(Xa)×ψ₁(Xa) = {bei_prime_Xa:.6f}×{psi2_Xa:.6f} - {ber_prime_Xa:.6f}×{psi1_Xa:.6f} = {Z_a:.6f}")
                    st.write(f"**Zd** = [ber(Xa)×ψ₂(Xa) + bei(Xa)×ψ₁(Xa)] / (Xa³×Za) = {Z_d:.6f}")
                    st.write(f"**Zv** = [ber'(Xa)×ψ₂(Xa) + bei'(Xa)×ψ₁(Xa)] / (Xa²×Za) = {Z_v:.6f}")
                    st.write(f"**Zw** = [ber'(Xa)×ber(Xa) + bei'(Xa)×bei(Xa)] / (Xa²×Za) = {Z_w:.6f}")
                    st.write(f"**Zm** = [ber'²(Xa) + bei'²(Xa)] / (Xa×Za) = {Z_m:.6f}")

            # Stockage des données pour l'étape suivante
            if 0.1 <= mu_star <= 0.6:
                st.session_state.donnees_etapes[3] = {
                    'disposition': disposition,
                    'h_sur_p': h_sur_p,
                    'E_star_sur_E': E_star_sur_E,
                    'nu_star': nu_star,
                    'E_e': E_e,
                    'X_a': X_a
                }

                st.session_state.coefficients_calcules[3] = {
                    'E_star_sur_E': E_star_sur_E,
                    'nu_star': nu_star,
                    'X_a': X_a,
                    'Z_a': Z_a,
                    'Z_d': Z_d,
                    'Z_v': Z_v,
                    'Z_w': Z_w,
                    'Z_m': Z_m,
                    'ber_Xa': ber_Xa,
                    'bei_Xa': bei_Xa,
                    'ber_prime_Xa': ber_prime_Xa,
                    'bei_prime_Xa': bei_prime_Xa,
                    'psi1_Xa': psi1_Xa,
                    'psi2_Xa': psi2_Xa
                }

                st.success(" Étape 3 terminée - Tous les coefficients calculés")

        # Vérification pour passer à l'étape suivante
        if 3 in st.session_state.coefficients_calcules:
            if st.button("Passer à l'étape 4"):
                st.session_state.etape_actuelle = 4
                st.rerun()
        else:
            st.warning(
                "️ Veuillez d'abord calculer tous les coefficients de l'étape 3 avant de passer à l'étape 4.")



    elif st.session_state.etape_actuelle == 4:

        st.markdown("## Étape 4 : Calcul des coefficients K, F, φ, Q₁, Qz₁, Qz₂ et U")

        st.markdown(f"**Configuration choisie :** {st.session_state.configuration_choisie}")

        # Récupération des données des étapes précédentes

        donnees_etape1 = st.session_state.donnees_etapes[1]

        coeffs_etape1 = st.session_state.coefficients_calcules[1]

        donnees_etape2 = st.session_state.donnees_etapes[2]

        coeffs_etape2 = st.session_state.coefficients_calcules[2]

        donnees_etape3 = st.session_state.donnees_etapes[3]

        coeffs_etape3 = st.session_state.coefficients_calcules[3]

        config = st.session_state.configuration_choisie

        st.markdown("### Paramètres requis pour l'étape 4")

        # Récupération automatique des paramètres des étapes précédentes

        E = donnees_etape1.get('E')  # Module d'élasticité (étape 1)

        E_e = donnees_etape3.get('E_e')  # Module équivalent (étape 3)

        v_e = donnees_etape3.get('nu_star')  # Coefficient Poisson équivalent (étape 3)

        D_o = coeffs_etape1.get('D_o')


        st.markdown("**Paramètre à saisir**")

        A = st.number_input("Diamètre extérieur plaque tubulaire A (mm)",

                                value=2900.0, min_value=1.0, max_value=500000.0,

                                help="Diamètre extérieur de la plaque tubulaire")

        if st.button("Calculer les coefficients de l'étape 4"):

            import math

            # Récupération des données nécessaires


            lambda_s = coeffs_etape2['lambda_s']

            lambda_c = coeffs_etape2['lambda_c']

            X_a = coeffs_etape3['X_a']

            Z_d = coeffs_etape3['Z_d']

            Z_v = coeffs_etape3['Z_v']

            Z_w = coeffs_etape3['Z_w']

            Z_m = coeffs_etape3['Z_m']

            rho_s =coeffs_etape1['rho_s']

            # 1. Calcul de K = A/D₀

            K = A / D_o

            # 2. Calcul de F

            F = ((1 - v_e) / E_e) * (lambda_s + lambda_c + E * math.log(K))

            # 3. Calcul de φ

            phi = (1 + v_e) * F

            # 4. Calcul de Q₁

            numerateur_Q1 = rho_s - 1 - phi * Z_v

            denominateur_Q1 = 1 - phi * Z_m

            Q_1 = numerateur_Q1 / denominateur_Q1

            # 5. Calcul de Qz₁

            Q_z1 = (Z_d + Q_1 * Z_w) * (X_a ** 4) / 2

            # 6. Calcul de Qz₂

            Q_z2 = (Z_v + Q_1 * Z_m) * (X_a ** 4) / 2

            # 7. Calcul de U

            numerateur_U = (Z_w + (rho_s - 1) * Z_m) * (X_a ** 4)

            denominateur_U = 1 - phi * Z_m

            U = numerateur_U / denominateur_U

            # Affichage des résultats concis

            st.markdown("###  Résultats des coefficients")

            col1, col2 = st.columns(2)

            with col1:

                st.write("**Coefficients principaux :**")

                st.write(f"• **K** = {K:.6f}")

                st.write(f"• **F** = {F:.6e} mm/N")

                st.write(f"• **φ** = {phi:.6e} mm/N")

                st.write(f"• **Q₁** = {Q_1:.6f}")

            with col2:

                st.write("**Coefficients dérivés :**")

                st.write(f"• **Qz₁** = {Q_z1:.6f}")

                st.write(f"• **Qz₂** = {Q_z2:.6f}")

                st.write(f"• **U** = {U:.6f}")

            # Section détails de calcul avec expandeur

            with st.expander("Détails calcul étape 4"):

                st.markdown("####  Données utilisées")

                st.write(f"**Données de l'étape 1 :**")

                st.write(f"• D₀ (diamètre faisceau) = {D_o} mm")

                st.write(f"• E (module élasticité) = {E} MPa")

                st.write(f"**Données de l'étape 2 :**")

                st.write(f"• λs = {lambda_s:.6e} N/mm")

                st.write(f"• λc = {lambda_c:.6e} N/mm")

                st.write(f"**Données de l'étape 3 :**")

                st.write(f"• Xa = {X_a:.6f}")

                st.write(f"• Zd = {Z_d:.6f}")

                st.write(f"• Zv = {Z_v:.6f}")

                st.write(f"• Zw = {Z_w:.6f}")

                st.write(f"• Zm = {Z_m:.6f}")

                st.write(f"**Paramètres de l'étape 4 :**")

                st.write(f"• D₀ = {D_o} mm")

                st.write(f"• Ee = {E_e} MPa")

                st.write(f"• νe = {v_e}")

                st.write(f"• ρs = {rho_s}")

                st.markdown("---")

                st.markdown("####  Calcul de K = A/D₀")

                st.write(f"**Formule :** K = A / D₀")

                st.write(f"**Résultat :** K = {K:.6f}")

                st.markdown("---")

                st.markdown("####  Calcul de F")

                st.write("**Formule :** F = ((1 - νe)/Ee) × (λs + λc + E × ln(K))")

                # Calcul détaillé de F

                terme_1_minus_ve = 1 - v_e

                terme_ln_K = math.log(K)

                terme_E_ln_K = E * terme_ln_K

                terme_somme_lambda = lambda_s + lambda_c + terme_E_ln_K

                terme_division = terme_1_minus_ve / E_e

                st.write(
                    f"**Résultat  :** F = {terme_division:.6e} × {terme_somme_lambda:.2e} = {F:.6e} mm/N")

                st.markdown("---")

                st.markdown("####  Calcul de φ = (1 + νe) × F")

                terme_1_plus_ve = 1 + v_e

                st.write(f"**Formule :** φ = (1 + νe) × F")

                st.write(f"**Résultat :** φ = {phi:.6e} mm/N")

                st.markdown("---")

                st.markdown("####  Calcul de Q₁")

                st.write("**Formule :** Q₁ = (ρs - 1 - φ × Zv) / (1 - φ × Zm)")

                # Calcul détaillé de Q₁

                terme_rho_moins_1 = rho_s - 1

                terme_phi_Zv = phi * Z_v

                terme_phi_Zm = phi * Z_m

                numerateur_Q1_detail = terme_rho_moins_1 - terme_phi_Zv

                denominateur_Q1_detail = 1 - terme_phi_Zm

                st.write(
                    f"**Résultat :** Q₁ = {numerateur_Q1_detail:.6f} / {denominateur_Q1_detail:.6f} = {Q_1:.6f}")

                st.markdown("---")

                st.markdown("####  Calcul de Qz₁")

                st.write("**Formule :** Qz₁ = (Zd + Q₁ × Zw) × Xa⁴ / 2")

                # Calcul détaillé de Qz₁

                terme_Q1_Zw = Q_1 * Z_w

                terme_parentheses_Qz1_detail = Z_d + terme_Q1_Zw

                terme_Xa_puissance_4 = X_a ** 4

                st.write(
                    f"**Résultat :** Qz₁ = {terme_parentheses_Qz1_detail:.6f} × {terme_Xa_puissance_4:.6f} / 2 = {Q_z1:.6f}")

                st.markdown("---")

                st.markdown("####  Calcul de Qz₂")

                st.write("**Formule :** Qz₂ = (Zv + Q₁ × Zm) × Xa⁴ / 2")

                # Calcul détaillé de Qz₂

                terme_Q1_Zm = Q_1 * Z_m

                terme_parentheses_Qz2_detail = Z_v + terme_Q1_Zm

                st.write(
                    f"**Résultat :** Qz₂ = {terme_parentheses_Qz2_detail:.6f} × {terme_Xa_puissance_4:.6f} / 2 = {Q_z2:.6f}")

                st.markdown("---")

                st.markdown("####  Calcul de U")

                st.write("**Formule :** U = (Zw + (ρs - 1) × Zm) × Xa⁴ / (1 - φ × Zm)")

                # Calcul détaillé de U

                terme_rho_moins_1_Zm = terme_rho_moins_1 * Z_m

                numerateur_U_parentheses = Z_w + terme_rho_moins_1_Zm

                numerateur_U_complet = numerateur_U_parentheses * terme_Xa_puissance_4

                st.write(
                    f"**Résultat :** U = {numerateur_U_complet:.6f} / {denominateur_Q1_detail:.6f} = {U:.6f}")

            # Stockage des données pour l'étape suivante

            st.session_state.donnees_etapes[4] = {

                'D_0': D_o,

                'E_e': E_e,

                'v_e': v_e,

                'rho_s': rho_s,

                'E': E

            }

            st.session_state.coefficients_calcules[4] = {

                'K': K,

                'F': F,

                'phi': phi,

                'Q_1': Q_1,

                'Q_z1': Q_z1,

                'Q_z2': Q_z2,

                'U': U

            }

            st.success(" Étape 4 terminée - Tous les coefficients K, F, φ, Q₁, Qz₁, Qz₂ et U calculés")

        # Vérification pour passer à l'étape suivante

        if 4 in st.session_state.coefficients_calcules:

            if st.button("Passer à l'étape 5"):
                st.session_state.etape_actuelle = 5

                st.rerun()

        else:

            st.warning(
                " Veuillez d'abord calculer tous les coefficients de l'étape 4 avant de passer à l'étape 5.")


    elif st.session_state.etape_actuelle == 5:

        st.markdown("## Étape 5 : Définition des cas de charges et calcul des coefficients ")

        st.markdown(f"**Configuration choisie :** {st.session_state.configuration_choisie}")

        # Récupération des données des étapes précédentes

        donnees_etape1 = st.session_state.donnees_etapes[1]

        coeffs_etape1 = st.session_state.coefficients_calcules[1]

        donnees_etape2 = st.session_state.donnees_etapes[2]

        coeffs_etape2 = st.session_state.coefficients_calcules[2]

        donnees_etape3 = st.session_state.donnees_etapes[3]

        coeffs_etape3 = st.session_state.coefficients_calcules[3]

        donnees_etape4 = st.session_state.donnees_etapes[4]

        coeffs_etape4 = st.session_state.coefficients_calcules[4]

        config = st.session_state.configuration_choisie

        # Définition des cas de charges

        st.markdown("###  Définition des cas de charges")

        # Affichage des cas de charges selon la configuration

        if config == "Configuration D":

            st.info("**Configuration D** : 3 cas de charges seulement")

            cas_charges = {

                "Cas 1": {"Pt": "≠ 0", "Ps": "= 0", "ΔT": "= 0"},

                "Cas 2": {"Pt": "= 0", "Ps": "≠ 0", "ΔT": "= 0"},

                "Cas 3": {"Pt": "≠ 0", "Ps": "≠ 0", "ΔT": "= 0"}

            }

        else:

            st.info("**Configurations A, B, C** : 7 cas de charges")

            cas_charges = {

                "Cas 1": {"Pt": "≠ 0", "Ps": "= 0", "ΔT": "= 0"},

                "Cas 2": {"Pt": "= 0", "Ps": "≠ 0", "ΔT": "= 0"},

                "Cas 3": {"Pt": "≠ 0", "Ps": "≠ 0", "ΔT": "= 0"},

                "Cas 4": {"Pt": "= 0", "Ps": "= 0", "ΔT": "≠ 0"},

                "Cas 5": {"Pt": "≠ 0", "Ps": "= 0", "ΔT": "≠ 0"},

                "Cas 6": {"Pt": "= 0", "Ps": "≠ 0", "ΔT": "≠ 0"},

                "Cas 7": {"Pt": "≠ 0", "Ps": "≠ 0", "ΔT": "≠ 0"}

            }

        # Tableau des cas de charges

        col1, col2, col3, col4 = st.columns(4)

        with col1:

            st.write("**Cas**")

        with col2:

            st.write("**Pt**")

        with col3:

            st.write("**Ps**")

        with col4:

            st.write("**ΔT**")

        for cas, valeurs in cas_charges.items():
            col1, col2, col3, col4 = st.columns(4)

            with col1:
                st.write(cas)

            with col2:
                st.write(valeurs["Pt"])

            with col3:
                st.write(valeurs["Ps"])

            with col4:
                st.write(valeurs["ΔT"])

        st.markdown("###  Paramètres requis pour l'étape 5")

        col1, col2, col3 = st.columns(3)

        with col1:

            st.markdown("**Pressions de calcul**")

            Pt = st.number_input("Pression intérieure côté tubes Pt (MPa)",

                                value=0.7, min_value=0.0, max_value=100.0,

                                help="Pression de calcul côté tubes")

            Ps = st.number_input("Pression intérieure calandre Ps (MPa)",

                                value=1.2, min_value=0.0, max_value=100.0,

                                help="Pression de calcul calandre")

            st.markdown("**Températures (°C)**")

            T_prime = st.number_input("Température plaque tubulaire T' (°C)",

                                    value=300.0, min_value=-10000000000.0, max_value=100000000000000.0,

                                    help="Température du métal de la plaque tubulaire")

            T_prime_s = st.number_input("Température calandre T's (°C)",

                                        value=208.5, min_value=-200000000000.0, max_value=10000000000000.0,

                                        help="Température du métal de la virole")

            if config == "Configuration A":

                T_prime_c = st.number_input("Température virole T'c (°C)",

                                            value=21.1, min_value=-2000000000000000.0, max_value=1000000000000000.0,

                                            help="Température du métal de la calandre")

            else:

                T_prime_c = 0.0

        with col2:

            st.markdown("**Coefficients de dilatation thermique (×10⁻⁶/°C)**")

            alpha_prime = st.number_input("α' plaque tubulaire (×10⁻⁶/°C)",

                                        value=13.3, min_value=0.0, max_value=50000.0,

                                        help="Coefficient moyen dilatation plaque tubulaire")

            alpha_prime_s = st.number_input("α's calandre (×10⁻⁶/°C)",

                                            value=12.7, min_value=0.0, max_value=50000.0,

                                            help="Coefficient moyen dilatation calandre")

            if config == "Configuration A":

                alpha_prime_c = st.number_input("α'c virole (×10⁻⁶/°C)",

                                                value=11.5, min_value=0.0, max_value=5000000.0,

                                                help="Coefficient moyen dilatation virole")

            else:

                alpha_prime_c = 0.0

            st.markdown("**Températures tubes moyennes (°C)**")

            T_tm = st.number_input("Température moyenne tubes T_tm (°C)",

                                value=180.35, min_value=-2000000000000.0, max_value=1000000000000000.0,

                                help="Pour calcul γ - cas thermiques")

            T_sm = st.number_input("Température moyenne virole T_sm (°C)",

                                value=208.5, min_value=-200000000.0, max_value=100000000000000000.0,

                                help="Pour calcul γ - cas thermiques")

        with col3:

            st.markdown("**Coefficients de dilatation tubes/virole (×10⁻⁶/°C)**")

            alpha_tm = st.number_input("α_tm tubes (×10⁻⁶/°C)",

                                    value=12.6, min_value=0.0, max_value=500000000.0,

                                    help="Coefficient dilatation thermique tubes")

            alpha_sm = st.number_input("α_sm virole (×10⁻⁶/°C)",

                                    value=12.7, min_value=0.0, max_value=5000000000.0,

                                    help="Coefficient dilatation thermique calandre")



            if config == "Configuration B":

                Gc = st.number_input("Diamètre réaction joint virole Gc (mm)",

                                    value=1.0, min_value=1.0, max_value=1000000000.0)

                C = st.number_input("Diamètre cercle de boulons C (mm)",

                                    value=1.0, min_value=1.0, max_value=10000000000.0)

                Gs = 0.0

                G1 = 0.0

            elif config == "Configuration C":

                Gc = st.number_input("Diamètre réaction joint virole Gc (mm)",

                                    value=1.0, min_value=1.0, max_value=1000000000.0)

                G1 = st.number_input("Point médian contact bride G₁ (mm)",

                                    value=1.0, min_value=1.0, max_value=10000000000000.0)

                C = 0.0

                Gs = 0.0

            elif config == "Configuration D":

                Gc = st.number_input("Diamètre réaction joint virole Gc (mm)",

                                    value=1.0, min_value=1.0, max_value=100011111110.0)

                Gs = st.number_input("Diamètre réaction joint calandre Gs (mm)",

                                    value=1.0, min_value=1.0, max_value=10000000000000000.0)

                C = 0.0

                G1 = 0.0

            else:  # Configuration A

                Gc = 0.0

                Gs = 0.0

                C = 0.0

                G1 = 0.0

        if st.button("Calculer les coefficients de l'étape 5"):

            import math

            # Récupération des données nécessaires des étapes précédentes

            h = donnees_etape1['h']

            L = donnees_etape2['L']

            a_0 = coeffs_etape1['a_o']

            rho_s = coeffs_etape1['rho_s']

            rho_c = coeffs_etape1['rho_c']

            # Coefficients des étapes précédentes

            k_s = coeffs_etape2['k_s']

            beta_s = coeffs_etape2['beta_s']

            delta_s = coeffs_etape2['delta_s']

            k_c = coeffs_etape2['k_c']

            beta_c = coeffs_etape2['beta_c']

            delta_c = coeffs_etape2['delta_c']

            U = coeffs_etape4['U']

            # Récupération des paramètres matériaux

            if config != "Configuration D":

                E_s = donnees_etape2['E_s']

                t_s = donnees_etape2['t_s']

                a_s = coeffs_etape1['a_s']

            else:

                E_s = t_s = a_s = 0

            if config == "Configuration A":

                E_c = donnees_etape2['E_c']

                t_c = donnees_etape2['t_c']

                a_c = coeffs_etape1['a_c']

            else:

                E_c = t_c = a_c = 0

            # Constantes

            T_a = 20.0  # Température ambiante en °C

            # === CALCULS PRINCIPAUX ===

            # 1. Calcul de ωs

            omega_s = rho_s * k_s * beta_s * delta_s * (1 + h * beta_s)

            # 2. Calcul de ωse

            terme_rho_s = (rho_s ** 2 - 1) * (rho_s - 1) / 4

            omega_se = a_0 ** 2 * terme_rho_s - omega_s

            # 3. Calcul de ωc

            omega_c = rho_c * k_c * beta_c * delta_c * (1 + h * beta_c)

            # 4. Calcul de ωce

            terme_rho_c = ((rho_c ** 2 + 1) * (rho_c - 1) / 4) - ((rho_c - 1) / 2)

            omega_ce = a_0 ** 2 * terme_rho_c - omega_c

            # 5. Calcul de γb selon la configuration

            D_0 = coeffs_etape1['D_o']

            if config == "Configuration A":

                gamma_b = 0.0

            elif config == "Configuration B":

                gamma_b = (Gc - C) / D_0

            elif config == "Configuration C":

                gamma_b = (Gc - G1) / D_0

            elif config == "Configuration D":

                gamma_b = (Gc - Gs) / D_0

            # 6. Calcul des températures moyennes selon la configuration

            if config == "Configuration A":

                T_r = (T_prime + T_prime_s + T_prime_c) / 3

            else:  # Configurations B, C, D

                T_r = (T_prime + T_prime_s) / 2

            # 7. Calcul des températures effectives

            if config in ["Configuration A", "Configuration B", "Configuration C"]:

                T_se = (T_prime_s + T_r) / 2

            else:

                T_se = 0.0

            if config == "Configuration A":

                T_ce = (T_prime_c + T_r) / 2

            else:

                T_ce = 0.0

            # 8. Calcul des pressions thermiques

            # Conversion des coefficients de dilatation (×10⁻⁶ → valeurs normales)

            alpha_prime_norm = alpha_prime * 1e-6

            alpha_prime_s_norm = alpha_prime_s * 1e-6

            alpha_prime_c_norm = alpha_prime_c * 1e-6

            if config in ["Configuration A", "Configuration B", "Configuration C"]:

                P_se = (E_s * t_s / a_s) * (alpha_prime_s_norm * (T_se - T_a) - alpha_prime_norm * (T_r - T_a))

            else:

                P_se = 0.0

            if config == "Configuration A":

                P_ce = (E_c * t_c / a_c) * (alpha_prime_c_norm * (T_ce - T_a) - alpha_prime_norm * (T_r - T_a))

            else:

                P_ce = 0.0

            # 9. Calcul de P_omega

            P_omega = (U / a_0 ** 2) * (omega_s * P_se - omega_c * P_ce)

            # 10. Calcul de γ pour les cas thermiques

            alpha_tm_norm = alpha_tm * 1e-6

            alpha_sm_norm = alpha_sm * 1e-6

            gamma_thermique = (alpha_tm_norm * (T_tm - T_a) - alpha_sm_norm * (T_sm - T_a)) * L

            # Affichage des résultats

            st.markdown("###  Résultats des coefficients")

            col1, col2 = st.columns(2)

            with col1:

                st.write("**Coefficients ω :**")

                st.write(f"• **ωs** = {omega_s:.6e}")

                st.write(f"• **ωse** = {omega_se:.6e}")

                st.write(f"• **ωc** = {omega_c:.6e}")

                st.write(f"• **ωce** = {omega_ce:.6e}")

                st.write("**Températures calculées :**")

                st.write(f"• **T_r** = {T_r:.2f} °C")

                st.write(f"• **T_se** = {T_se:.2f} °C")

                if config == "Configuration A":
                    st.write(f"• **T_ce** = {T_ce:.2f} °C")

            with col2:

                st.write("**Pressions thermiques :**")

                st.write(f"• **P_se** = {P_se:.6e} MPa")

                if config == "Configuration A":
                    st.write(f"• **P_ce** = {P_ce:.6e} MPa")

                st.write(f"• **P_ω** = {P_omega:.6e} MPa")

                st.write("**Coefficients γ :**")

                st.write(f"• **γb** = {gamma_b:.6f}")

                st.write(f"• **γ (thermique)** = {gamma_thermique:.6e} mm")

            # === CAS DE CHARGES ===

            st.markdown("###  Application aux cas de charges")

            # Création d'un tableau récapitulatif

            resultats_cas = {}

            for i, (cas, conditions) in enumerate(cas_charges.items(), 1):

                # Détermination des valeurs selon le cas

                pt_val = Pt if conditions["Pt"] == "≠ 0" else 0.0

                ps_val = Ps if conditions["Ps"] == "≠ 0" else 0.0

                # γ selon les conditions thermiques

                if conditions["ΔT"] == "= 0":

                    gamma_val = 0.0

                    p_omega_val = 0.0

                else:

                    gamma_val = gamma_thermique

                    p_omega_val = P_omega

                resultats_cas[cas] = {

                    'Pt': pt_val,

                    'Ps': ps_val,

                    'γ': gamma_val,

                    'P_ω': p_omega_val

                }

            # Affichage du tableau des cas

            col1, col2, col3, col4, col5 = st.columns(5)

            with col1:

                st.write("**Cas**")

            with col2:

                st.write("**Pt (MPa)**")

            with col3:

                st.write("**Ps (MPa)**")

            with col4:

                st.write("**γ (mm)**")

            with col5:

                st.write("**P_ω (MPa)**")

            for cas, valeurs in resultats_cas.items():

                col1, col2, col3, col4, col5 = st.columns(5)

                with col1:

                    st.write(cas)

                with col2:

                    st.write(f"{valeurs['Pt']:.3f}")

                with col3:

                    st.write(f"{valeurs['Ps']:.3f}")

                with col4:

                    if valeurs['γ'] == 0:

                        st.write("0")

                    else:

                        st.write(f"{valeurs['γ']:.2e}")

                with col5:

                    if valeurs['P_ω'] == 0:

                        st.write("0")

                    else:

                        st.write(f"{valeurs['P_ω']:.2e}")

            # Section détails de calcul avec expandeur

            with st.expander(" Détails des calculs de l'étape 5"):

                st.markdown("###  Calcul des coefficients ω")

                st.markdown("#### ωs - Coefficient calandre")

                st.write("**Formule :** ωs = ρs × ks × βs × δs × (1 + h × βs)")

                st.write(
                    f"**ωs** = {rho_s:.4f} × {k_s:.2e} × {beta_s:.6f} × {delta_s:.2e} × (1 + {h} × {beta_s:.6f})")

                st.write(f"**ωs** = {omega_s:.6e}")

                st.markdown("#### ωse - Coefficient calandre étendu")

                st.write("**Formule :** ωse = a₀² × [(ρs² - 1) × (ρs - 1) / 4] - ωs")

                st.write(f"**ωse** = {a_0}² × [({rho_s:.4f}² - 1) × ({rho_s:.4f} - 1) / 4] - {omega_s:.6e}")

                st.write(f"**ωse** = {a_0 ** 2:.2f} × {terme_rho_s:.6f} - {omega_s:.6e} = {omega_se:.6e}")

                st.markdown("#### ωc - Coefficient virole")

                st.write("**Formule :** ωc = ρc × kc × βc × δc × (1 + h × βc)")

                st.write(
                    f"**ωc** = {rho_c:.4f} × {k_c:.2e} × {beta_c:.6f} × {delta_c:.2e} × (1 + {h} × {beta_c:.6f})")

                st.write(f"**ωc** = {omega_c:.6e}")

                st.markdown("#### ωce - Coefficient virole étendu")

                st.write("**Formule :** ωce = a₀² × [((ρc² + 1) × (ρc - 1) / 4) - ((ρc - 1) / 2)] - ωc")

                st.write(f"**ωce** = {a_0}² × {terme_rho_c:.6f} - {omega_c:.6e} = {omega_ce:.6e}")

                st.markdown("---")

                st.markdown("###  Calcul des températures")

                if config == "Configuration A":

                    st.write("**Configuration A :** T_r = (T' + T's + T'c) / 3")

                    st.write(f"**T_r** = ({T_prime} + {T_prime_s} + {T_prime_c}) / 3 = {T_r:.2f} °C")

                else:

                    st.write("**Configurations B, C, D :** T_r = (T' + T's) / 2")

                    st.write(f"**T_r** = ({T_prime} + {T_prime_s}) / 2 = {T_r:.2f} °C")

                if config in ["Configuration A", "Configuration B", "Configuration C"]:
                    st.write("**T_se** = (T's + T_r) / 2")

                    st.write(f"**T_se** = ({T_prime_s} + {T_r:.2f}) / 2 = {T_se:.2f} °C")

                if config == "Configuration A":
                    st.write("**T_ce** = (T'c + T_r) / 2")

                    st.write(f"**T_ce** = ({T_prime_c} + {T_r:.2f}) / 2 = {T_ce:.2f} °C")

                st.markdown("---")

                st.markdown("###  Calcul des pressions thermiques")

                if config in ["Configuration A", "Configuration B", "Configuration C"]:
                    st.write("**P_se** = (Es × ts / as) × [α's × (T_se - Ta) - α' × (T_r - Ta)]")

                    st.write(
                        f"**P_se** = ({E_s} × {t_s} / {a_s:.1f}) × [{alpha_prime_s}×10⁻⁶ × ({T_se:.2f} - {T_a}) - {alpha_prime}×10⁻⁶ × ({T_r:.2f} - {T_a})]")

                    st.write(f"**P_se** = {P_se:.6e} MPa")

                if config == "Configuration A":
                    st.write("**P_ce** = (Ec × tc / ac) × [α'c × (T_ce - Ta) - α' × (T_r - Ta)]")

                    st.write(
                        f"**P_ce** = ({E_c} × {t_c} / {a_c:.1f}) × [{alpha_prime_c}×10⁻⁶ × ({T_ce:.2f} - {T_a}) - {alpha_prime}×10⁻⁶ × ({T_r:.2f} - {T_a})]")

                    st.write(f"**P_ce** = {P_ce:.6e} MPa")

                st.write("**P_ω** = (U / a₀²) × [ωs × P_se - ωc × P_ce]")

                st.write(
                    f"**P_ω** = ({U:.6f} / {a_0}²) × [{omega_s:.6e} × {P_se:.6e} - {omega_c:.6e} × {P_ce:.6e}]")

                st.write(f"**P_ω** = {P_omega:.6e} MPa")

                st.markdown("---")

                st.markdown("###  Calcul des coefficients γ")

                st.write(f"**γb** (selon configuration {config}) = {gamma_b:.6f}")

                if config == "Configuration B":

                    st.write(f"**γb** = (Gc - C) / D₀ = ({Gc} - {C}) / {D_0} = {gamma_b:.6f}")

                elif config == "Configuration C":

                    st.write(f"**γb** = (Gc - G₁) / D₀ = ({Gc} - {G1}) / {D_0} = {gamma_b:.6f}")

                elif config == "Configuration D":

                    st.write(f"**γb** = (Gc - Gs) / D₀ = ({Gc} - {Gs}) / {D_0} = {gamma_b:.6f}")

                else:

                    st.write("**Configuration A :** γb = 0")

                st.write("**γ (thermique)** = [α_tm × (T_tm - Ta) - α_sm × (T_sm - Ta)] × L")

                st.write(
                    f"**γ** = [{alpha_tm}×10⁻⁶ × ({T_tm} - {T_a}) - {alpha_sm}×10⁻⁶ × ({T_sm} - {T_a})] × {L}")

                st.write(f"**γ** = {gamma_thermique:.6e} mm")

            # Stockage des données pour l'étape suivante

            st.session_state.donnees_etapes[5] = {

                'Pt': Pt, 'Ps': Ps,

                'T_prime': T_prime, 'T_prime_s': T_prime_s, 'T_prime_c': T_prime_c,

                'alpha_prime': alpha_prime, 'alpha_prime_s': alpha_prime_s, 'alpha_prime_c': alpha_prime_c,

                'T_tm': T_tm, 'T_sm': T_sm, 'alpha_tm': alpha_tm, 'alpha_sm': alpha_sm,

                'Gc': Gc, 'Gs': Gs, 'C': C, 'G1': G1,

                'T_a': T_a

            }

            st.session_state.coefficients_calcules[5] = {

                'omega_s': omega_s, 'omega_se': omega_se, 'omega_c': omega_c, 'omega_ce': omega_ce,

                'gamma_b': gamma_b, 'gamma_thermique': gamma_thermique,

                'T_r': T_r, 'T_se': T_se, 'T_ce': T_ce,

                'P_se': P_se, 'P_ce': P_ce, 'P_omega': P_omega,

                'cas_charges': resultats_cas

            }

            st.success(" Étape 5 terminée - Tous les coefficients ω, γ et cas de charges calculés")

        # Vérification pour passer à l'étape suivante

        if 5 in st.session_state.coefficients_calcules:

            if st.button("Passer à l'étape 6"):
                st.session_state.etape_actuelle = 6

                st.rerun()

        else:

            st.warning(
                " Veuillez d'abord calculer tous les coefficients de l'étape 5 avant de passer à l'étape 6.")






    elif st.session_state.etape_actuelle == 6:

        st.markdown("## Étape 6 : Calcul des pressions équivalentes P'_s, P'_t, P_γ, P_W, P_rim et P_e")

        st.markdown(f"**Configuration choisie :** {st.session_state.configuration_choisie}")

        # Récupération des données des étapes précédentes

        donnees_etape1 = st.session_state.donnees_etapes[1]

        coeffs_etape1 = st.session_state.coefficients_calcules[1]

        donnees_etape2 = st.session_state.donnees_etapes[2]

        coeffs_etape2 = st.session_state.coefficients_calcules[2]

        donnees_etape3 = st.session_state.donnees_etapes[3]

        coeffs_etape3 = st.session_state.coefficients_calcules[3]

        donnees_etape4 = st.session_state.donnees_etapes[4]

        coeffs_etape4 = st.session_state.coefficients_calcules[4]

        donnees_etape5 = st.session_state.donnees_etapes[5]

        coeffs_etape5 = st.session_state.coefficients_calcules[5]

        config = st.session_state.configuration_choisie

        st.markdown("### Paramètres requis pour l'étape 6")

        col1, col2, col3 = st.columns(3)

        with col1:

            st.markdown("**Paramètres géométriques**")

            DJ = st.number_input("Diamètre intérieur soufflet DJ (mm)",

                                value=2920.0, min_value=1.0, max_value=1000100000.0,

                                help="Diamètre intérieur du soufflet au niveau de la hauteur de sa convolution FIG.UHX-13.1 page 288")

            if config != "Configuration A":
                st.markdown("**Paramètres pour calcul W (Configurations B, C, D)**")

                Ab = st.number_input("Aire section transversale boulons Ab (mm²)",

                                    value=1.0, min_value=0.0, max_value=100000.0,

                                    help="Aire de la section transversale des boulons")

                Sb = st.number_input("Contrainte admissible boulons température calcul Sb (MPa)",

                                    value=1.0, min_value=1.0, max_value=10000000.0,

                                    help="Contrainte admissible dans les boulons à la température de calcul")

                Sa = st.number_input("Contrainte admissible boulons température ambiante Sa (MPa)",

                                    value=150.0, min_value=1.0, max_value=10000000.0,

                                    help="Contrainte admissible dans les boulons à température ambiante")

        with col2:

            if config != "Configuration A":

                b = st.number_input("Largeur face contact joint b (mm)",

                                    value=1.0, min_value=0.1, max_value=1000000.0,

                                    help="Largeur effective de la face de contact du joint")

                y = st.number_input("Charge unitaire mise en place joint y (MPa)",

                                        value=1.0, min_value=1.0, max_value=500.0,

                                        help="Voir tableau 2-5.1 pages 355-356")



            else:

                # Configuration A

                Ab = Sb = Sa = b = y = 0.0

        with col3:

            if config != "Configuration A":

                # Paramètres selon la configuration pour le calcul de G

                if config == "Configuration B":

                    G = donnees_etape5.get('C', 900.0)  # Diamètre cercle de boulons

                    st.info(f"G = C = {G} mm (diamètre cercle de boulons)")

                elif config == "Configuration C":

                    G = donnees_etape5.get('G1', 950.0)  # Point médian contact bride

                    st.info(f"G = G₁ = {G} mm (point médian contact bride)")

                elif config == "Configuration D":

                    # Pour configuration D, G est la moyenne de Gc et Gs

                    Gc = donnees_etape5.get('Gc', 1000.0)

                    Gs = donnees_etape5.get('Gs', 800.0)

                    G = (Gc + Gs) / 2

                    st.info(f"G = (Gc + Gs)/2 = ({Gc} + {Gs})/2 = {G} mm")

            else:

                G = 0.0

                st.info("Configuration A : W = 0 (pas de calcul W requis)")

        if st.button("Calculer les pressions de l'étape 6"):

            import math

            # Récupération des données nécessaires

            # Étape 1

            N_t = donnees_etape1['N_t']

            x_s = coeffs_etape1['x_s']

            x_t = coeffs_etape1['x_t']

            a_0 = coeffs_etape1['a_o']

            rho_s = coeffs_etape1['rho_s']

            D_0 = coeffs_etape1['D_o']

            # Étape 2

            K_t = coeffs_etape2['K_t']

            K_st = coeffs_etape2['K_st']

            J = coeffs_etape2['J']

            # Étape 3

            nu_star = coeffs_etape3['nu_star']

            # Étape 4

            Q_z1 = coeffs_etape4['Q_z1']

            Q_z2 = coeffs_etape4['Q_z2']

            U = coeffs_etape4['U']

            # Étape 5

            omega_se = coeffs_etape5['omega_se']

            omega_ce = coeffs_etape5['omega_ce']

            P_omega = coeffs_etape5['P_omega']

            gamma_b = coeffs_etape5['gamma_b']

            cas_charges = coeffs_etape5['cas_charges']

            # Paramètres matériaux

            if config != "Configuration D":

                Ds = donnees_etape1.get('Ds')

            else:

                Ds = donnees_etape5.get('Gs')  # Pour config D, utiliser Gs

            # Coefficient de Poisson des tubes (approximation)

            v_t = nu_star  # Utilisation de ν* comme approximation pour νt

            v_s = donnees_etape2.get('v_s') if config != "Configuration D" else 0.3

            # === CALCULS DES PRESSIONS ===

            # 1. Calcul de W selon la configuration

            if config == "Configuration A":

                W = 0.0

                st.write("**Configuration A :** W = 0")

            else:

                # Calcul de Wm1 et Wm2

                Wm1 = 0.0  # Généralement nul pour les cas considérés

                Wm2 = 3.14159 * b * G * y

                # Calcul de Am1 et Am2

                Am1 = Wm1 / Sb if Sb > 0 else 0.0

                Am2 = Wm2 / Sa if Sa > 0 else 0.0

                # Am = max(Am1, Am2)

                Am = max(Am1, Am2)

                # W = (Am + Ab) * Sa / 2

                W = (Am + Ab) * Sa / 2

            # Stockage des résultats pour chaque cas de charge

            resultats_cas_6 = {}

            for cas, valeurs_cas in cas_charges.items():

                Pt_cas = valeurs_cas['Pt']

                Ps_cas = valeurs_cas['Ps']

                gamma_cas = valeurs_cas['γ']

                P_omega_cas = valeurs_cas['P_ω']

                # 2. Calcul de P'_s

                terme1_Ps = x_s

                terme2_Ps = 2 * (1 - x_s) * v_t

                terme3_Ps = (2 / K_st) * ((Ds / D_0) ** 2 )* v_s if K_st != 0 else 0

                terme4_Ps = -((rho_s ** 2) - 1) / (J * K_st) if (J * K_st) != 0 else 0

                terme5_Ps = ((1 - J) / (2 * J * K_st)) * (((DJ ** 2) - (Ds ** 2)) / (D_0 ** 2)) if (
                                                                                                        J * K_st) != 0 else 0

                facteur_Ps = terme1_Ps + terme2_Ps + terme3_Ps + terme4_Ps + terme5_Ps

                P_prime_s = facteur_Ps * Ps_cas

                # 3. Calcul de P'_t

                terme1_Pt = x_t

                terme2_Pt = 2 * (1 - x_t) * v_t

                terme3_Pt = 1 / (J * K_st) if (J * K_st) != 0 else 0

                facteur_Pt = terme1_Pt + terme2_Pt + terme3_Pt

                P_prime_t = facteur_Pt * Pt_cas

                # 4. Calcul de P_γ

                P_gamma = ((N_t * K_t) / (math.pi *( a_0 ** 2))) * gamma_cas

                # 5. Calcul de P_W

                P_W = (-U / (a_0**2)) * ((gamma_b *W)/(2*math.pi)) if a_0 != 0 else 0

                # 6. Calcul de P_rim

                P_rim = (-U / (a_0 ** 2)) * ((omega_se * Ps_cas) - (omega_ce * Pt_cas)) if a_0 != 0 else 0

                # 7. Calcul de P_e selon le cas de charge

                denominateur_Pe = 1 + J * K_st * (Q_z1 + (rho_s - 1) * Q_z2)

                facteur_Pe = (J * K_st) / denominateur_Pe if denominateur_Pe != 0 else 0

                if cas in ["Cas 1", "Cas 2", "Cas 3"]:

                    # Cas 1, 2, 3 : sans P_ω

                    numerateur_Pe = (P_prime_s - P_prime_t) + P_gamma + P_W + P_rim

                else:

                    # Cas 4, 5, 6, 7 : avec P_ω

                    numerateur_Pe = (P_prime_s - P_prime_t) + P_gamma + P_omega_cas + P_W + P_rim

                P_e = facteur_Pe * numerateur_Pe

                # Stockage des résultats

                resultats_cas_6[cas] = {

                    'P_prime_s': P_prime_s,

                    'P_prime_t': P_prime_t,

                    'P_gamma': P_gamma,

                    'P_W': P_W,

                    'P_rim': P_rim,

                    'P_e': P_e,

                    'facteur_Ps': facteur_Ps,

                    'facteur_Pt': facteur_Pt

                }

            # === AFFICHAGE DES RÉSULTATS ===


            # Tableau récapitulatif des résultats par cas

            st.markdown("###  Résultats des calculs")

            # En-têtes du tableau

            col1, col2, col3, col4, col5, col6, col7 = st.columns(7)

            with col1:
                st.write("**Cas**")

            with col2:
                st.write("**P's (MPa)**")

            with col3:
                st.write("**P't (MPa)**")

            with col4:
                st.write("**Pγ (MPa)**")

            with col5:
                st.write("**PW (MPa)**")

            with col6:
                st.write("**Prim (MPa)**")

            with col7:
                st.write("**Pe (MPa)**")

            # Lignes de données

            for cas, resultats in resultats_cas_6.items():
                col1, col2, col3, col4, col5, col6, col7 = st.columns(7)

                with col1: st.write(cas)

                with col2: st.write(f"{resultats['P_prime_s']:.4f}")

                with col3: st.write(f"{resultats['P_prime_t']:.4f}")

                with col4: st.write(f"{resultats['P_gamma']:.4f}")

                with col5: st.write(f"{resultats['P_W']:.4f}")

                with col6: st.write(f"{resultats['P_rim']:.4f}")

                with col7: st.write(f"**{resultats['P_e']:.4f}**")

            # Section détails de calcul avec expandeur

            with st.expander(" Détails des calculs de l'étape 6"):

                st.markdown("###  Formules utilisées")

                st.markdown("#### P's - Pression équivalente côté virole")

                st.latex(
                    r"P'_s = \left[ x_s + 2(1-x_s)v_t + \frac{2}{K_{st}}\left(\frac{D_s}{D_0}\right)^2 v_s - \frac{\rho_s^2-1}{J \cdot K_{st}} + \frac{1-J}{2J \cdot K_{st}} \cdot \frac{D_J^2-D_s^2}{D_0^2} \right] \cdot P_s")

                st.markdown("#### P't - Pression équivalente côté tubes")

                st.latex(r"P'_t = \left[ x_t + 2(1-x_t)v_t + \frac{1}{J \cdot K_{st}} \right] \cdot P_t")

                st.markdown("#### Pγ - Pression due à la dilatation différentielle")

                st.latex(r"P_\gamma = \frac{N_t \cdot K_t}{\pi \cdot a_0^2} \cdot \gamma")

                st.markdown("#### PW - Pression due à la charge des boulons")

                st.latex(r"P_W := \frac{-U}{a_0^2} \cdot \frac{\gamma_b}{2\pi} \cdot W")

                st.markdown("#### Prim - Pression au bord de la plaque")

                st.latex(r"P_{rim} = \frac{-U}{a_0^2} \cdot (\omega_{se} \cdot P_s - \omega_{ce} \cdot P_t)")

                st.markdown("#### Pe - Pression équivalente totale")

                st.latex(
                    r"P_e = \frac{J \cdot K_{st}}{1 + J \cdot K_{st}(Q_{z1} + (\rho_s-1)Q_{z2})} \cdot \left[ (P'_s - P'_t) + P_\gamma + P_\omega + P_W + P_{rim} \right]")


            # Stockage des données pour l'étape suivante

            st.session_state.donnees_etapes[6] = {

                'DJ': DJ,

                'Ab': Ab,

                'Sb': Sb,

                'Sa': Sa,

                'b': b,

                'y': y,

                'G': G,

                'W': W,

                'v_t': v_t,

                'v_s': v_s

            }

            st.session_state.coefficients_calcules[6] = {

                'W': W,

                'resultats_cas': resultats_cas_6

            }

            st.success(" Étape 6 terminée - Toutes les pressions équivalentes calculées")

        # Vérification pour passer à l'étape suivante

        if 6 in st.session_state.coefficients_calcules:

            if st.button("Passer à l'étape 7"):
                st.session_state.etape_actuelle = 7

                st.rerun()

        else:

            st.warning(
                "️ Veuillez d'abord calculer toutes les pressions de l'étape 6 avant de passer à l'étape 7.")



    elif st.session_state.etape_actuelle == 7:

        st.markdown("## Étape 7 : Calcul des contraintes de flexion maximales")

        st.markdown(f"**Configuration choisie :** {st.session_state.configuration_choisie}")

        # Récupération des données des étapes précédentes

        donnees_etape1 = st.session_state.donnees_etapes[1]

        coeffs_etape1 = st.session_state.coefficients_calcules[1]

        donnees_etape2 = st.session_state.donnees_etapes[2]

        coeffs_etape2 = st.session_state.coefficients_calcules[2]

        donnees_etape3 = st.session_state.donnees_etapes[3]

        coeffs_etape3 = st.session_state.coefficients_calcules[3]

        donnees_etape4 = st.session_state.donnees_etapes[4]

        coeffs_etape4 = st.session_state.coefficients_calcules[4]

        donnees_etape5 = st.session_state.donnees_etapes[5]

        coeffs_etape5 = st.session_state.coefficients_calcules[5]

        donnees_etape6 = st.session_state.donnees_etapes[6]

        coeffs_etape6 = st.session_state.coefficients_calcules[6]

        config = st.session_state.configuration_choisie

        st.markdown("### Paramètres requis pour l'étape 7")

        S = float(donnees_etape1.get('S'))

        # Affichage de la valeur de Xa calculée à l'étape 3

        X_a = coeffs_etape3['X_a']

        st.markdown(f"**Xa calculé à l'étape 3 :** {X_a:.6f}")

        if st.button("Calculer les contraintes de flexion de l'étape 7"):

            import math

            from math import factorial

            # Récupération des données nécessaires

            # Étape 1

            h = donnees_etape1['h']

            mu_e = coeffs_etape1['mu_star']

            a_0 = coeffs_etape1['a_o']

            h_prime_g = coeffs_etape1['h_prime_g']

            # Étape 3

            X_a = coeffs_etape3['X_a']

            Z_a = coeffs_etape3['Z_a']

            Z_m = coeffs_etape3['Z_m']

            ber_prime_Xa = coeffs_etape3['ber_prime_Xa']

            bei_prime_Xa = coeffs_etape3['bei_prime_Xa']

            psi1_Xa = coeffs_etape3['psi1_Xa']

            psi2_Xa = coeffs_etape3['psi2_Xa']

            nu_star = coeffs_etape3['nu_star']

            # Étape 4

            Q_1 = coeffs_etape4['Q_1']

            phi = coeffs_etape4['phi']

            # Étape 5

            omega_se = coeffs_etape5['omega_se']

            omega_ce = coeffs_etape5['omega_ce']

            omega_s = coeffs_etape5['omega_s']

            omega_c = coeffs_etape5['omega_c']

            gamma_b = coeffs_etape5['gamma_b']

            P_se = coeffs_etape5['P_se']

            P_ce = coeffs_etape5['P_ce']

            cas_charges = coeffs_etape5['cas_charges']

            # Étape 6

            W = coeffs_etape6['W']

            resultats_cas_6 = coeffs_etape6['resultats_cas']


            # Fonctions pour calculer ber, bei et leurs dérivées

            def ber(x, m_val=20):

                result = 0

                for n in range(m_val):
                    terme = ((-1) ** n) * ((x / 2) ** (4 * n)) / (factorial(2 * n) ** 2)

                    result += terme

                return result


            def bei(x, m_val=20):

                result = 0

                for n in range(1, m_val + 1):
                    terme = ((-1) ** (n - 1)) * ((x / 2) ** (4 * n - 2)) / (factorial(2 * n - 1) ** 2)

                    result += terme

                return result


            def ber_prime(x, m_val=20):

                result = 0

                for n in range(1, m_val + 1):
                    terme = ((-1) ** n) * (2 * n) * ((x / 2) ** (4 * n - 1)) / (factorial(2 * n) ** 2)

                    result += terme

                return result


            def bei_prime(x, m_val=20):

                result = 0

                for n in range(1, m_val + 1):
                    terme = ((-1) ** (n - 1)) * (2 * n - 1) * ((x / 2) ** (4 * n - 3)) / (

                            factorial(2 * n - 1) ** 2)

                    result += terme

                return result


            # Fonction pour calculer ψ1 et ψ2 pour une valeur x donnée

            def psi_functions(x):

                ber_x = ber(x)

                bei_x = bei(x)

                ber_prime_x = ber_prime(x)

                bei_prime_x = bei_prime(x)

                psi1_x = bei_x + ((1 - nu_star) / x) * ber_prime_x if x != 0 else 0

                psi2_x = ber_x - ((1 - nu_star) / x) * bei_prime_x if x != 0 else 0

                return psi1_x, psi2_x, ber_prime_x, bei_prime_x


            # Valeurs de x selon le tableau UHX-13.1

            valeurs_x_base = [0.0001,0.0002,0.0003,0.0004,0.0005,0.0006,0.0007,0.0008,0.0009,
                            0.001, 0.002, 0.003, 0.004, 0.005, 0.006, 0.007, 0.008, 0.009,
                            0.01, 0.02, 0.03, 0.04, 0.05, 0.06, 0.07, 0.08, 0.09,
                            0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0,
                            1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, 2.0,
                            2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7, 2.8, 2.9, 3.0,
                            3.1, 3.2, 3.3, 3.4, 3.5, 3.6, 3.7, 3.8, 3.9, 4.0,
                            4.5, 5.0, 5.5, 6.0, 6.5, 7.0, 7.5, 8.0, 8.5, 9.0,
                            9.5, 10.0, 10.5, 11.0, 11.5, 12.0, 12.5, 13.0, 13.5, 14.0,
                            14.5, 15.0, 15.5, 16.0, 16.5, 17.0, 17.5, 18.0, 18.5, 19.0,
                            19.5, 20.0,20.3, 20.5, 21.0]

            # Filtrage des valeurs x selon la condition 0 < x ≤ Xa

            valeurs_x = [x for x in valeurs_x_base if 0 < x <= X_a]

            st.markdown(f"### Valeurs de x utilisées pour les calculs")

            st.markdown(f"**Condition :** 0 < x ≤ Xa = {X_a:.6f}")


            if not valeurs_x:
                st.error(f" Aucune valeur de x du tableau UHX-13.1 ne satisfait 0 < x ≤ {X_a:.6f}")

                st.markdown("**Solution :** Augmentez l'épaisseur h ou vérifiez les paramètres d'entrée")



            # Stockage des résultats pour chaque cas de charge

            resultats_cas_7 = {}

            for cas, valeurs_cas in cas_charges.items():

                Pt_cas = valeurs_cas['Pt']

                Ps_cas = valeurs_cas['Ps']

                P_e_cas = resultats_cas_6[cas]['P_e']

                # 1. Calcul de Q_2 selon le type de cas

                if cas in ["Cas 1", "Cas 2", "Cas 3"]:

                    # Cas 1, 2, 3

                    numerateur_Q2 = ((omega_se * Ps_cas) - (omega_ce * Pt_cas)) + ((gamma_b *W) / (2 * math.pi))

                    denominateur_Q2 = 1 + (phi * Z_m)

                    Q_2 = numerateur_Q2 / denominateur_Q2 if denominateur_Q2 != 0 else 0

                else:

                    # Cas 4, 5, 6, 7

                    terme1_Q2 = (omega_se * Ps_cas) - (omega_ce * Pt_cas)

                    terme2_Q2 = (omega_s * P_se) - (omega_c * P_ce)

                    numerateur_Q2 = terme1_Q2 - terme2_Q2

                    terme3_Q2 = ((gamma_b * W) / (2 * math.pi))

                    denominateur_Q2 = (1 + (phi * Z_m))

                    Q_2 = numerateur_Q2 + terme3_Q2 / denominateur_Q2 if denominateur_Q2 != 0 else 0

                # 2. Calcul de Q_3 si Pe ≠ 0

                if abs(P_e_cas) > 1e-10:  # Pe ≠ 0

                    Q_3 = Q_1 +( (2 * Q_2) / (P_e_cas * (a_0 ** 2)))

                    # 3. Calcul de Fm = max|Fm(x)|

                    Fm_values = []

                    for x in valeurs_x:

                        # Calcul des fonctions pour x

                        psi1_x, psi2_x, ber_prime_x, bei_prime_x = psi_functions(x)

                        # Calcul de Qv(x)

                        if abs(Z_a) > 1e-10:

                            Q_v_x = ((psi1_Xa * psi2_x) - (psi2_Xa * psi1_x)) / (X_a * Z_a)

                        else:

                            Q_v_x = 0

                        # Calcul de Qm(x)

                        if abs(Z_a) > 1e-10:

                            Q_m_x = ((bei_prime_Xa * psi2_x) - (ber_prime_Xa * psi1_x)) / Z_a

                        else:

                            Q_m_x = 0

                        # Calcul de Fm(x)

                        F_m_x = (Q_v_x + (Q_3 * Q_m_x)) / 2

                        Fm_values.append(abs(F_m_x))

                    # Fm = max|Fm(x)|

                    F_m = max(Fm_values) if Fm_values else 0

                    # 4. Calcul de la contrainte σ pour Pe ≠ 0

                    if mu_e > 0 and (h - h_prime_g) > 0:

                        sigma = (((1.5 * F_m) / mu_e) * ((2 * a_0) / (h - h_prime_g)) ** 2) * P_e_cas

                    else:

                        sigma = 0


                else:  # Pe = 0

                    Q_3 = 0

                    F_m = 0

                    # Calcul de la contrainte σ pour Pe = 0

                    if mu_e > 0 and (h - h_prime_g) > 0:

                        sigma = (6 * Q_2) / (mu_e * (h - h_prime_g) ** 2)

                    else:

                        sigma = 0

                # 5. Vérification des critères selon le cas de charge

                if cas in ["Cas 1", "Cas 2", "Cas 3"]:

                    # Cas 1, 2, 3 : |σ| ≤ 1.5 * S

                    limite_contrainte = 1.5 * S

                    critere_verifie = abs(sigma) <= limite_contrainte

                    type_contrainte = "1.5 × S"

                else:

                    # Cas 4, 5, 6, 7 : |σ| ≤ Sps = 3 * S

                    limite_contrainte = 3 * S

                    critere_verifie = abs(sigma) <= limite_contrainte

                    type_contrainte = "Sps = 3 × S"

                # Stockage des résultats

                resultats_cas_7[cas] = {

                    'Q_2': Q_2,

                    'Q_3': Q_3,

                    'F_m': F_m,

                    'sigma': sigma,

                    'limite_contrainte': limite_contrainte,

                    'critere_verifie': critere_verifie,

                    'type_contrainte': type_contrainte,

                    'P_e': P_e_cas

                }

            # === AFFICHAGE DES RÉSULTATS ===

            st.markdown("###  Résultats des contraintes de flexion")

            # Tableau récapitulatif des résultats par cas

            col1, col2, col3, col4, col5, col6, col7 = st.columns(7)

            with col1:

                st.write("**Cas**")

            with col2:

                st.write("**Q₂**")

            with col3:

                st.write("**Q₃**")

            with col4:

                st.write("**Fm**")

            with col5:

                st.write("**σ (MPa)**")

            with col6:

                st.write("**Limite**")

            with col7:

                st.write("**Vérifié**")

            # Vérification globale

            tous_verifies = True

            for cas, resultats in resultats_cas_7.items():

                col1, col2, col3, col4, col5, col6, col7 = st.columns(7)

                with col1:

                    st.write(cas)

                with col2:

                    st.write(f"{resultats['Q_2']:.4f}")

                with col3:

                    st.write(f"{resultats['Q_3']:.4f}")

                with col4:

                    st.write(f"{resultats['F_m']:.4f}")

                with col5:

                    st.write(f"{resultats['sigma']:.2f}")

                with col6:

                    st.write(f"{resultats['limite_contrainte']:.1f}")

                with col7:

                    if resultats['critere_verifie']:

                        st.write("✅")

                    else:

                        st.write("❌")

                        tous_verifies = False

            # Message de conclusion

            if tous_verifies:

                st.success(

                    "✅ **RÉSULTAT :** L'épaisseur supposée de la plaque tubulaire est acceptable pour la flexion.")

            else:

                st.error(

                    "❌ **RÉSULTAT :** Augmentez l'épaisseur supposée de la plaque tubulaire h et retournez à l'étape 1.")

            # Section détails de calcul avec expandeur

            with st.expander(" Détails des calculs de l'étape 7"):

                st.markdown("###  Paramètres de calcul")

                st.markdown(f"**Xa (étape 3) :** {X_a:.6f}")

                st.markdown(f"**Condition sur x :** 0 < x ≤ {X_a:.6f}")

                st.markdown("###  Formules utilisées")

                st.markdown("#### Q₂ - Cas 1, 2, 3")

                st.latex(

                    r"Q_2 = \frac{(\omega_{se} \cdot P_s - \omega_{ce} \cdot P_t) + \frac{\gamma_b}{2\pi} \cdot W}{1 + \varphi \cdot Z_m}")

                st.markdown("#### Q₂ - Cas 4, 5, 6, 7")

                st.latex(

                    r"Q_2 = \frac{(\omega_{se} \cdot P_s - \omega_{ce} \cdot P_t) - (\omega_s \cdot P_{se} - \omega_c \cdot P_{ce})+(\frac{\gamma_b}{2\pi} \cdot W) }{ (1 + \varphi \cdot Z_m)}")

                st.markdown("#### Q₃ (si Pe ≠ 0)")

                st.latex(r"Q_3 = Q_1 + \frac{2 \cdot Q_2}{P_e \cdot a_0^2}")

                st.markdown("#### Fonctions Qv(x) et Qm(x)")

                st.latex(

                    r"Q_v(x) = \frac{\psi_1(X_a) \cdot \psi_2(x) - \psi_2(X_a) \cdot \psi_1(x)}{X_a \cdot Z_a}")

                st.latex(

                    r"Q_m(x) = \frac{\text{bei}'(X_a) \cdot \psi_2(x) - \text{ber}'(X_a) \cdot \psi_1(x)}{Z_a}")

                st.markdown("#### Fm")

                st.latex(r"F_m = \frac{Q_v(x) + Q_3 \cdot Q_m(x)}{2}")

                st.write("Avec Fm = max|Fm(x)| pour toutes les valeurs x où 0 < x ≤ Xa")

                st.markdown("#### Contrainte σ")

                st.write("**Si Pe ≠ 0 :**")

                st.latex(

                    r"\sigma = \left(\frac{15 \cdot F_m}{\mu_e}\right) \cdot \left(\frac{2 \cdot a_0}{h - h'_g}\right)^2 \cdot P_e")

                st.write("**Si Pe = 0 :**")

                st.latex(r"\sigma = \frac{6 \cdot Q_2}{\mu_e \cdot (h - h'_g)^2}")

                st.markdown("#### Critères de vérification")

                st.write("**Cas 1, 2, 3 :** |σ| ≤ 1.5 × S")

                st.write("**Cas 4, 5, 6, 7 :** |σ| ≤ Sps = 3 × S")

            # Stockage des données pour l'étape suivante

            st.session_state.donnees_etapes[7] = {

                'S': S,

                'X_a': X_a,

                'valeurs_x_utilisees': valeurs_x

            }

            st.session_state.coefficients_calcules[7] = {

                'resultats_cas': resultats_cas_7,

                'tous_verifies': tous_verifies

            }

            st.success("✅ Étape 7 terminée - Toutes les contraintes de flexion calculées")

        # Vérification pour passer à l'étape suivante

        if 7 in st.session_state.coefficients_calcules:

            if st.button("Passer à l'étape 8"):
                st.session_state.etape_actuelle = 8

                st.rerun()

        else:

            st.warning(

                " Veuillez d'abord calculer toutes les contraintes de l'étape 7 avant de passer à l'étape 8.")



    elif st.session_state.etape_actuelle == 8:
        st.markdown("## Étape 8 : Calcul des contraintes de cisaillement")
        st.markdown(f"**Configuration choisie :** {st.session_state.configuration_choisie}")

        # Récupération des données des étapes précédentes
        donnees_etape1 = st.session_state.donnees_etapes[1]
        coeffs_etape1 = st.session_state.coefficients_calcules[1]
        donnees_etape6 = st.session_state.donnees_etapes[6]
        coeffs_etape6 = st.session_state.coefficients_calcules[6]
        donnees_etape7 = st.session_state.donnees_etapes[7]
        coeffs_etape7 = st.session_state.coefficients_calcules[7]

        config = st.session_state.configuration_choisie


        st.markdown("**Contrainte admissible**")
        S = donnees_etape7['S']
        st.info(f"Contrainte admissible S = {S} MPa (de l'étape 7)")

        if st.button("Calculer les contraintes de cisaillement de l'étape 8"):
            import math

            # Récupération des données nécessaires
            # Étape 1
            h = donnees_etape1['h']
            mu = coeffs_etape1['mu']
            a_0 = coeffs_etape1['a_o']
            D_0 = coeffs_etape1['D_o']

            # Étape 6
            resultats_cas_6 = coeffs_etape6['resultats_cas']

            # Stockage des résultats pour chaque cas de charge
            resultats_cas_8 = {}

            # Seuil pour déterminer quelle formule utiliser
            seuil_Pe = (3.2 * S * mu * h) / D_0

            for cas, resultats_cas_6_item in resultats_cas_6.items():
                P_e_cas = resultats_cas_6_item['P_e']

                # 1. Vérification du seuil |Pe|
                utiliser_formule_alternative = abs(P_e_cas) > seuil_Pe

                if not utiliser_formule_alternative:
                    # Formule standard : τ = (1/(2μ)) × (a₀/h) × Pe
                    if mu > 0 and h > 0:
                        tau = ((1 / (2 * mu)) * (a_0 / h) )* P_e_cas
                    else:
                        tau = 0
                    formule_utilisee = "Standard"

                else:
                    st.markdown("**Paramètres géométriques pour calcul alternatif**")

                    Cp = st.number_input("périmètre de la disposition des tubes Cp (mm)",
                                        value=8718.0, min_value=1.0, max_value=10000000000.0,
                                        help="voir  Figure UHX-12.2 page 180")

                    Ap = st.number_input("surface totale enfermée par la ligne (Cp) Ap (mm²)",
                                        value=5486.0, min_value=1.0, max_value=100000000000.0,
                                        help="surface totale enfermée par la ligne (Cp)")

                    # Formule alternative : τ = (1/(4h)) × (1/h) × (4Ap/Cp) × P
                    # Note: Dans cette formule, P semble être Pe
                    if h > 0 and Cp > 0:
                        tau = ((1 / (4 * h)) * ((1 / h) * (4 * Ap / Cp)) )* P_e_cas
                    else:
                        tau = 0
                    formule_utilisee = "Alternative"

                # 2. Vérification du critère |τ| ≤ 0.8 × S
                limite_cisaillement = 0.8 * S
                critere_verifie = abs(tau) <= limite_cisaillement

                # Stockage des résultats
                resultats_cas_8[cas] = {
                    'P_e': P_e_cas,
                    'seuil_Pe': seuil_Pe,
                    'utiliser_formule_alternative': utiliser_formule_alternative,
                    'tau': tau,
                    'limite_cisaillement': limite_cisaillement,
                    'critere_verifie': critere_verifie,
                    'formule_utilisee': formule_utilisee
                }

            # === AFFICHAGE DES RÉSULTATS ===

            st.markdown("###  Résultats des contraintes de cisaillement")


            # Tableau récapitulatif des résultats par cas
            col1, col2, col3, col4, col5, col6 = st.columns(6)
            with col1:
                st.write("**Cas**")
            with col2:
                st.write("**Pe (MPa)**")
            with col3:
                st.write("**Formule**")
            with col4:
                st.write("**τ (MPa)**")
            with col5:
                st.write("**Limite**")
            with col6:
                st.write("**Vérifié**")

            # Vérification globale
            tous_verifies = True

            for cas, resultats in resultats_cas_8.items():
                col1, col2, col3, col4, col5, col6 = st.columns(6)
                with col1:
                    st.write(cas)
                with col2:
                    st.write(f"{resultats['P_e']:.4f}")
                with col3:
                    st.write(resultats['formule_utilisee'])
                with col4:
                    st.write(f"{resultats['tau']:.3f}")
                with col5:
                    st.write(f"{resultats['limite_cisaillement']:.1f}")
                with col6:
                    if resultats['critere_verifie']:
                        st.write("✅")
                    else:
                        st.write("❌")
                        tous_verifies = False

            # Message de conclusion
            if tous_verifies:
                st.success(
                    "✅ **RÉSULTAT :** L'épaisseur supposée de la plaque tubulaire est acceptable au cisaillement.")
            else:
                st.error(
                    "❌ **RÉSULTAT :** Augmentez l'épaisseur supposée de la plaque tubulaire h et revenez à l'étape 1.")

            # Section détails de calcul avec expandeur
            with st.expander(" Détails des calculs de l'étape 8"):
                st.markdown("###  Formules utilisées")

                st.markdown("#### Seuil de décision")
                st.latex(r"\text{Seuil} = \frac{3.2 \cdot S \cdot \mu \cdot h}{D_0}")
                st.write(f"**Seuil calculé :** {seuil_Pe:.4f} MPa")

                st.markdown("#### Formule standard (si |Pe| ≤ seuil)")
                st.latex(r"\tau = \left(\frac{1}{2\mu}\right) \cdot \left(\frac{a_0}{h}\right) \cdot P_e")

                st.markdown("#### Formule alternative (si |Pe| > seuil)")
                st.latex(
                    r"\tau = \left(\frac{1}{4h}\right) \cdot \left(\frac{1}{h}\right) \cdot \left(\frac{4A_p}{C_p}\right) \cdot P")

                st.markdown("#### Critère de vérification")
                st.write("**Pour tous les cas :** |τ| ≤ 0.8 × S")
                st.write(f"**Limite calculée :** {0.8 * S:.1f} MPa")


            # Stockage des données pour l'étape suivante
            st.session_state.donnees_etapes[8] = {

                'seuil_Pe': seuil_Pe
            }

            st.session_state.coefficients_calcules[8] = {

                'resultats_cas': resultats_cas_8,
                'tous_verifies': tous_verifies,
                'seuil_Pe': seuil_Pe
            }

            st.success("✅ Étape 8 terminée - Toutes les contraintes de cisaillement calculées")

        # Vérification pour passer à l'étape suivante
        if 8 in st.session_state.coefficients_calcules:
            if st.button("Passer à l'étape 9"):
                st.session_state.etape_actuelle = 9
                st.rerun()
        else:
            st.warning(
                "⚠️ Veuillez d'abord calculer toutes les contraintes de l'étape 8 avant de passer à l'étape 9.")






    elif st.session_state.etape_actuelle == 9:

        st.markdown("## Étape 9 : Vérification de la contrainte axiale dans les tubes")

        st.markdown(f"**Configuration choisie :** {st.session_state.configuration_choisie}")

        # Récupération des données des étapes précédentes

        donnees_etape1 = st.session_state.donnees_etapes[1]

        coeffs_etape1 = st.session_state.coefficients_calcules[1]

        donnees_etape2 = st.session_state.donnees_etapes[2]

        coeffs_etape2 = st.session_state.coefficients_calcules[2]

        donnees_etape3 = st.session_state.donnees_etapes[3]

        coeffs_etape3 = st.session_state.coefficients_calcules[3]

        donnees_etape4 = st.session_state.donnees_etapes[4]

        coeffs_etape4 = st.session_state.coefficients_calcules[4]

        donnees_etape5 = st.session_state.donnees_etapes[5]

        coeffs_etape5 = st.session_state.coefficients_calcules[5]

        donnees_etape6 = st.session_state.donnees_etapes[6]

        coeffs_etape6 = st.session_state.coefficients_calcules[6]

        donnees_etape7 = st.session_state.donnees_etapes[7]

        coeffs_etape7 = st.session_state.coefficients_calcules[7]

        config = st.session_state.configuration_choisie

        st.markdown("### Paramètres requis pour l'étape 9")
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("**Propriétés matériau tubes**")

            S_t = st.number_input("Contrainte admissible tubes St (MPa)",

                                value=136.0,

                                min_value=1.0, max_value=100000000000.0,

                                help="Contrainte admissible du matériau du tube à la température de calcul")

            T_t = st.number_input("Température calcul tubes Tt (°C)",

                                value=300.0, min_value=-20000000000.0, max_value=1000000000000.0,

                                help="Température de calcul du tube")
        with col2:
            S_yt = st.number_input("Limite élasticité tubes Sy,t (MPa)",

                                value=260.0, min_value=1.0, max_value=1000000000.0,

                                help="Limite d'élasticité du matériau du tube à Tt (Tableau Y-1)")

            l_portee = st.number_input("Portée non soutenue tube l (mm)",

                                    value=1484.0, min_value=1.0, max_value=2000000000.0,

                                    help="Portée non soutenue du tube à l'étude")

            k_support = st.selectbox("Mode de support k",

                                    [0.6, 0.8, 1.0],

                                    index=0,

                                    help="0.6: entre plaques tubulaires, 0.8: plaque-support, 1.0: entre supports")

        if st.button("Calculer les contraintes axiales tubes de l'étape 9"):

            import math

            from math import factorial

            # Récupération des données nécessaires

            # Étape 1

            x_s = coeffs_etape1['x_s']

            x_t = coeffs_etape1['x_t']

            a_0 = coeffs_etape1['a_o']

            dt = donnees_etape1['dt']

            tt = donnees_etape1['tt']

            # Étape 2

            E_T = donnees_etape1['E_T']

            # Étape 3

            X_a = coeffs_etape3['X_a']

            Z_a = coeffs_etape3['Z_a']

            nu_star = coeffs_etape3['nu_star']

            ber_Xa = coeffs_etape3['ber_Xa']

            bei_Xa = coeffs_etape3['bei_Xa']

            ber_prime_Xa = coeffs_etape3['ber_prime_Xa']

            bei_prime_Xa = coeffs_etape3['bei_prime_Xa']

            psi1_Xa = coeffs_etape3['psi1_Xa']

            psi2_Xa = coeffs_etape3['psi2_Xa']

            # Étape 4

            Q_3 = coeffs_etape4.get('Q_1', 0)  # Q_3 est calculé dans l'étape 7

            # Étape 5

            cas_charges = coeffs_etape5['cas_charges']

            # Étape 6

            resultats_cas_6 = coeffs_etape6['resultats_cas']

            # Étape 7

            resultats_cas_7 = coeffs_etape7['resultats_cas']


            # Fonctions pour calculer ber, bei

            def ber(x, m_val=20):

                result = 0

                for n in range(m_val):
                    terme = ((-1) ** n) * ((x / 2) ** (4 * n)) / (factorial(2 * n) ** 2)

                    result += terme

                return result


            def bei(x, m_val=20):

                result = 0

                for n in range(1, m_val + 1):
                    terme = ((-1) ** (n - 1)) * ((x / 2) ** (4 * n - 2)) / (factorial(2 * n - 1) ** 2)

                    result += terme

                return result


            def ber_prime(x, m_val=20):

                result = 0

                for n in range(1, m_val + 1):
                    terme = ((-1) ** n) * (2 * n) * ((x / 2) ** (4 * n - 1)) / (factorial(2 * n) ** 2)

                    result += terme

                return result


            def bei_prime(x, m_val=20):

                result = 0

                for n in range(1, m_val + 1):
                    terme = ((-1) ** (n - 1)) * (2 * n - 1) * ((x / 2) ** (4 * n - 3)) / (

                            factorial(2 * n - 1) ** 2)

                    result += terme

                return result


            # Valeurs de x selon le tableau UHX-13.2

            valeurs_x_base = [0.0001, 0.0002, 0.0003, 0.0004, 0.0005, 0.0006, 0.0007, 0.0008, 0.0009,

                                0.001, 0.002, 0.003, 0.004, 0.005, 0.006, 0.007, 0.008, 0.009,

                                0.01, 0.02, 0.03, 0.04, 0.05, 0.06, 0.07, 0.08, 0.09,

                                0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0,

                                1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, 2.0,

                                2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7, 2.8, 2.9, 3.0,

                                3.1, 3.2, 3.3, 3.4, 3.5, 3.6, 3.7, 3.8, 3.9, 4.0,

                                4.5, 5.0, 5.5, 6.0, 6.5, 7.0, 7.5, 8.0, 8.5, 9.0,

                                9.5, 10.0, 10.5, 11.0, 11.5, 12.0, 12.5, 13.0, 13.5, 14.0,

                                14.5, 15.0, 15.5, 16.0, 16.5, 17.0, 17.5, 18.0, 18.5, 19.0,

                                19.5, 20.0, 20.3, 20.5, 21.0]

            # Filtrage des valeurs x selon la condition 0 < x ≤ Xa

            valeurs_x = [x for x in valeurs_x_base if 0 < x <= X_a]

            # Stockage des résultats pour chaque cas de charge

            resultats_cas_9 = {}

            besoin_flambement = False

            for cas, valeurs_cas in cas_charges.items():

                Pt_cas = valeurs_cas['Pt']

                Ps_cas = valeurs_cas['Ps']

                P_e_cas = resultats_cas_6[cas]['P_e']

                Q_2_cas = resultats_cas_7[cas]['Q_2']

                Q_3_cas = resultats_cas_7[cas]['Q_3']

                # 1. Calcul de Zd(x) et Zw(x) pour toutes les valeurs x

                Ft_values = []

                for x in valeurs_x:

                    # Calcul des fonctions pour x

                    ber_x = ber(x)

                    bei_x = bei(x)

                    # Calcul de Zd(x)

                    if abs(Z_a) > 1e-10:

                        Z_d_x = ((ber_x * psi2_Xa) + (bei_x * psi1_Xa)) / ((X_a ** 3) * Z_a)


                    else:

                        Z_d_x = 0

                    # Calcul de Zw(x)

                    if abs(Z_a) > 1e-10:

                        Z_w_x = ((ber_prime_Xa * ber_x) + (bei_prime_Xa * bei_x)) / ((X_a ** 2) * Z_a)


                    else:

                        Z_w_x = 0

                    # Calcul de Ft(x)

                    if abs(P_e_cas) > 1e-10:  # Pe ≠ 0

                        F_t_x = ((Z_d_x + (Q_3_cas * Z_w_x)) * (X_a ** 4)) / 2


                    else:  # Pe = 0

                        F_t_x = (Z_w_x * (X_a ** 4)) / 2

                    Ft_values.append(F_t_x)

                # 2. Calcul de Ft,min et Ft,max

                if Ft_values:

                    Ft_min = abs(min(Ft_values))

                    Ft_max = abs(max(Ft_values))


                else:

                    Ft_min = Ft_max = 0

                # 3. Calcul des contraintes σt,1 et σt,2

                if abs(x_t - x_s) > 1e-10:

                    terme_commun = Ps_cas * x_s - Pt_cas * x_t

                    if abs(P_e_cas) > 1e-10:  # Pe ≠ 0

                        sigma_t1 = (terme_commun - (P_e_cas * Ft_min)) / (x_t - x_s)

                        sigma_t2 = (terme_commun - (P_e_cas * Ft_max)) / (x_t - x_s)


                    else:  # Pe = 0

                        terme_Q2 = (2 * Q_2_cas) / (a_0 ** 2)

                        sigma_t1 = (terme_commun - (terme_Q2 * Ft_min)) / (x_t - x_s)

                        sigma_t2 = (terme_commun - (terme_Q2 * Ft_max)) / (x_t - x_s)


                else:

                    sigma_t1 = sigma_t2 = 0

                # 4. Calcul de σt,max

                sigma_t_max = max(abs(sigma_t1), abs(sigma_t2))

                # 5. Vérification des critères selon le cas de charge

                if cas in ["Cas 1", "Cas 2", "Cas 3"]:

                    # Cas 1, 2, 3 : σt,max ≤ St

                    limite_contrainte = S_t

                    critere_verifie = sigma_t_max <= limite_contrainte

                    type_contrainte = "St"


                else:

                    # Cas 4, 5, 6, 7 : σt,max ≤ 2*St

                    limite_contrainte = 2 * S_t

                    critere_verifie = sigma_t_max <= limite_contrainte

                    type_contrainte = "2 × St"

                # 6. Vérification si flambement nécessaire

                flambement_necessaire = (sigma_t1 < 0) or (sigma_t2 < 0)

                if flambement_necessaire:
                    besoin_flambement = True

                # Stockage des résultats

                resultats_cas_9[cas] = {

                    'Ft_min': Ft_min,

                    'Ft_max': Ft_max,

                    'sigma_t1': sigma_t1,

                    'sigma_t2': sigma_t2,

                    'sigma_t_max': sigma_t_max,

                    'limite_contrainte': limite_contrainte,

                    'critere_verifie': critere_verifie,

                    'type_contrainte': type_contrainte,

                    'flambement_necessaire': flambement_necessaire,

                    'P_e': P_e_cas

                }

            # === AFFICHAGE DES RÉSULTATS ===

            st.markdown("### ✅ Résultats des contraintes axiales dans les tubes")

            # Tableau récapitulatif

            col1, col2, col3, col4, col5, col6, col7, col8 = st.columns(8)

            with col1:

                st.write("**Cas**")

            with col2:

                st.write("**Ft,min**")

            with col3:

                st.write("**Ft,max**")

            with col4:

                st.write("**σt,1 (MPa)**")

            with col5:

                st.write("**σt,2 (MPa)**")

            with col6:

                st.write("**σt,max (MPa)**")

            with col7:

                st.write("**Limite**")

            with col8:

                st.write("**Vérifié**")

            tous_verifies = True

            for cas, resultats in resultats_cas_9.items():

                col1, col2, col3, col4, col5, col6, col7, col8 = st.columns(8)

                with col1:

                    st.write(cas)

                with col2:

                    st.write(f"{resultats['Ft_min']:.4f}")

                with col3:

                    st.write(f"{resultats['Ft_max']:.4f}")

                with col4:

                    if resultats['sigma_t1'] < 0:

                        st.write(f"**{resultats['sigma_t1']:.2f}**")


                    else:

                        st.write(f"{resultats['sigma_t1']:.2f}")

                with col5:

                    if resultats['sigma_t2'] < 0:

                        st.write(f"**{resultats['sigma_t2']:.2f}**")


                    else:

                        st.write(f"{resultats['sigma_t2']:.2f}")

                with col6:

                    st.write(f"{resultats['sigma_t_max']:.2f}")

                with col7:

                    st.write(f"{resultats['limite_contrainte']:.1f}")

                with col8:

                    if resultats['critere_verifie']:

                        st.write("✅")


                    else:

                        st.write("❌")

                        tous_verifies = False

            # === VÉRIFICATION FLAMBEMENT SI NÉCESSAIRE ===

            if besoin_flambement:

                st.markdown("###  Vérification du flambement des tubes")

                st.markdown("**Paramètres pour flambement (si nécessaire)**")


                st.warning("️ Des contraintes négatives détectées → Vérification flambement requise")

                # Calculs pour flambement

                l_t = l_portee * k_support

                r_t = (1 / 4) * math.sqrt(dt ** 2 + (dt - 2 * tt) ** 2)

                F_t = l_t / r_t if r_t > 0 else 0

                C_t = math.sqrt((2 * math.pi ** 2 * E_T) / S_yt) if S_yt > 0 else 0



                # Vérification flambement pour chaque cas

                resultats_flambement = {}

                for cas, resultats in resultats_cas_9.items():

                    if resultats['flambement_necessaire']:

                        P_e_cas = resultats['P_e']

                        Q_3_cas = resultats_cas_7[cas]['Q_3']

                        Z_d = coeffs_etape3.get('Z_d', 0)

                        Z_w = coeffs_etape3.get('Z_w', 0)

                        # Calcul facteur sécurité Fs

                        if abs(P_e_cas) > 1e-10:  # Pe ≠ 0

                            Fs = max(3.25 - (0.25 * (Z_d + Q_3_cas * Z_w) * X_a ** 4), 1.25)


                        else:  # Pe = 0

                            Fs = 1.25

                        Fs = min(Fs, 2.0)  # Fs ≤ 2

                        # Calcul contrainte limite flambement Stb

                        if F_t >= C_t:

                            S_tb = min((math.pi ** 2 * E_T) / (Fs * F_t ** 2), S_t)


                        else:

                            S_tb = min((S_yt / Fs) * (1 - 1 / (2 * C_t * F_t)), S_t)

                        # Contrainte minimale

                        sigma_t_min = min(resultats['sigma_t1'], resultats['sigma_t2'])

                        # Vérification critère flambement

                        critere_flambement_ok = abs(sigma_t_min) <= S_tb

                        resultats_flambement[cas] = {

                            'Fs': Fs,

                            'S_tb': S_tb,

                            'sigma_t_min': sigma_t_min,

                            'critere_flambement_ok': critere_flambement_ok

                        }

                # Affichage résultats flambement

                if resultats_flambement:

                    col1, col2, col3, col4, col5 = st.columns(5)

                    with col1:

                        st.write("**Cas**")

                    with col2:

                        st.write("**Fs**")

                    with col3:

                        st.write("**Stb (MPa)**")

                    with col4:

                        st.write("**σt,min (MPa)**")

                    with col5:

                        st.write("**Flambement OK**")

                    flambement_ok = True

                    for cas, res_flamb in resultats_flambement.items():

                        col1, col2, col3, col4, col5 = st.columns(5)

                        with col1:

                            st.write(cas)

                        with col2:

                            st.write(f"{res_flamb['Fs']:.2f}")

                        with col3:

                            st.write(f"{res_flamb['S_tb']:.1f}")

                        with col4:

                            st.write(f"{res_flamb['sigma_t_min']:.2f}")

                        with col5:

                            if res_flamb['critere_flambement_ok']:

                                st.write("✅")


                            else:

                                st.write("❌")

                                flambement_ok = False

                    if not flambement_ok:
                        tous_verifies = False

            # Message de conclusion

            if tous_verifies:

                if besoin_flambement:

                    st.success(

                        "✅ **RÉSULTAT :** Conception du tube acceptable (contraintes et flambement vérifiés)")


                else:

                    st.success("✅ **RÉSULTAT :** Conception du tube acceptable (toutes contraintes positives)")


            else:

                st.error("❌ **RÉSULTAT :** Reconsidérer la conception du tube et revenir à l'Étape 1")

            # Section détails de calcul avec expandeur

            with st.expander(" Détails des calculs de l'étape 9"):

                st.markdown("###  Formules utilisées")

                st.markdown("#### 1. Calcul des fonctions Zd(x) et Zw(x)")

                st.latex(
                    r"Z_d(x) = \frac{\text{ber}(x) \cdot \psi_2(X_a) + \text{bei}(x) \cdot \psi_1(X_a)}{X_a^3 \cdot Z_a}")

                st.latex(
                    r"Z_w(x) = \frac{\text{ber}'(X_a) \cdot \text{ber}(x) + \text{bei}'(X_a) \cdot \text{bei}(x)}{X_a^2 \cdot Z_a}")

                st.markdown("#### 2. Calcul de Ft(x)")

                st.markdown("**Si Pe ≠ 0 :**")

                st.latex(r"F_t(x) = \frac{[Z_d(x) + Q_3 \cdot Z_w(x)] \cdot X_a^4}{2}")

                st.markdown("**Si Pe = 0 :**")

                st.latex(r"F_t(x) = \frac{Z_w(x) \cdot X_a^4}{2}")

                st.markdown("#### 3. Calcul des contraintes σt,1 et σt,2")

                st.markdown("**Si Pe ≠ 0 :**")

                st.latex(
                    r"\sigma_{t,1} = \frac{P_s \cdot x_s - P_t \cdot x_t - P_e \cdot F_{t,min}}{x_t - x_s}")

                st.latex(
                    r"\sigma_{t,2} = \frac{P_s \cdot x_s - P_t \cdot x_t - P_e \cdot F_{t,max}}{x_t - x_s}")

                st.markdown("**Si Pe = 0 :**")

                st.latex(
                    r"\sigma_{t,1} = \frac{P_s \cdot x_s - P_t \cdot x_t - \frac{2Q_2}{a_0^2} \cdot F_{t,min}}{x_t - x_s}")

                st.latex(
                    r"\sigma_{t,2} = \frac{P_s \cdot x_s - P_t \cdot x_t - \frac{2Q_2}{a_0^2} \cdot F_{t,max}}{x_t - x_s}")

                st.markdown("#### 4. Critères de vérification")

                st.markdown("**Cas 1, 2, 3 :** σt,max ≤ St")

                st.markdown("**Cas 4, 5, 6, 7 :** σt,max ≤ 2 × St")

                if besoin_flambement:
                    st.markdown("#### 5. Vérification au flambement (si contraintes négatives)")

                    st.latex(r"l_t = l \times k")

                    st.latex(r"r_t = \frac{1}{4}\sqrt{d_t^2 + (d_t - 2t_t)^2}")

                    st.latex(r"F_t = \frac{l_t}{r_t}")

                    st.latex(r"C_t = \sqrt{\frac{2\pi^2 E_T}{S_{y,t}}}")

                    st.markdown("**Facteur de sécurité Fs :**")

                    st.markdown("Si Pe ≠ 0 :")

                    st.latex(
                        r"F_s = \max\left(3.25 - 0.25(Z_d + Q_3 \cdot Z_w) \cdot X_a^4, 1.25\right) \leq 2.0")

                    st.markdown("Si Pe = 0 :")

                    st.latex(r"F_s = 1.25")

                    st.markdown("**Contrainte admissible au flambement Stb :**")

                    st.markdown("Si Ft ≥ Ct :")

                    st.latex(r"S_{tb} = \min\left(\frac{\pi^2 E_T}{F_s \cdot F_t^2}, S_t\right)")

                    st.markdown("Si Ft < Ct :")

                    st.latex(
                        r"S_{tb} = \min\left(\frac{S_{y,t}}{F_s}\left(1 - \frac{1}{2C_t F_t}\right), S_t\right)")

                    st.markdown("**Critère de flambement :** |σt,min| ≤ Stb")


            # Stockage des données

            st.session_state.donnees_etapes[9] = {

                'S_t': S_t,

                'T_t': T_t,

                'S_yt': S_yt if besoin_flambement else None,

                'l_portee': l_portee if besoin_flambement else None,

                'k_support': k_support if besoin_flambement else None,

                'besoin_flambement': besoin_flambement

            }

            st.session_state.coefficients_calcules[9] = {

                'resultats_cas': resultats_cas_9,

                'tous_verifies': tous_verifies,

                'resultats_flambement': resultats_flambement if besoin_flambement else {}

            }

            st.success("✅ Étape 9 terminée - Vérification contraintes tubes complète")

        # Vérification pour passer à l'étape suivante

        if 9 in st.session_state.coefficients_calcules:

            if st.button("Passer à l'étape 10"):
                st.session_state.etape_actuelle = 10

                st.rerun()


        else:

            st.warning(

                "️ Veuillez d'abord calculer toutes les contraintes de l'étape 9 avant de passer à l'étape 10.")



    elif st.session_state.etape_actuelle == 10:

        st.markdown("## Étape 10 : Calcul de la contrainte membrane axiale de la virole")

        st.markdown(f"**Configuration choisie :** {st.session_state.configuration_choisie}")

        # Récupération des données

        donnees_etape1 = st.session_state.donnees_etapes[1]

        coeffs_etape1 = st.session_state.coefficients_calcules[1]

        donnees_etape2 = st.session_state.donnees_etapes[2]

        coeffs_etape2 = st.session_state.coefficients_calcules[2]

        donnees_etape5 = st.session_state.donnees_etapes[5]

        coeffs_etape5 = st.session_state.coefficients_calcules[5]

        donnees_etape6 = st.session_state.donnees_etapes[6]

        coeffs_etape6 = st.session_state.coefficients_calcules[6]

        config = st.session_state.configuration_choisie

        st.markdown("### Paramètres requis pour l'étape 10")

        col1, col2 = st.columns(2)

        with col1:

            st.markdown("**Propriétés matériau virole**")

            # S = contrainte admissible de traction (ASME Section II)

            S = st.number_input("Contrainte maximale admissible de traction S (MPa)",

                                value=115.0, min_value=1.0, max_value=100000000.0,

                                help="Valeur maximale admissible de traction selon ASME Section II, Subpart 1")

            E_sw = st.number_input("Facteur efficacité soudure Esw",

                                    value=0.85, min_value=0.1, max_value=1.0,

                                    help="Facteur d'efficacité de la soudure de la virole")

            t_s = st.number_input("épaisseur minimale requise de la virole ts",

                                    value=0.85, min_value=0.1, max_value=100000000000.0,

                                    help="À partir de la partie 'dimensionnement de la virole'")


        with col2:

            S_s_Esw = S * E_sw  # Pour cas 1, 2, 3

            S_ps_s = 3 * S  # Pour cas 4, 5, 6, 7


        # === Calcul automatique de Ssb ===

        if config != "Configuration D":

            st.markdown("**Calcul du paramètre flambement virole Ss,b (compression longitudinale)**")

            # Récupération des paramètres géométriques pour A

            if config != "Configuration D":


                Ds = donnees_etape1['Ds']   # Ds: diamètre extérieur
                R0=(Ds+(2*t_s))/2

            else:

                R0 = donnees_etape5.get('Gs') / 2

            # Calcul de A

            if t_s > 0:

                A = 0.125 / (R0 / t_s)

            else:

                A = 0.0

            st.write(f"**A =  {A:.5f}** ")

            # Choix du mode d'obtention de B

            option = st.radio(

                "Sélectionnez la méthode pour déterminer B (selon la valeur de A et la courbe du code ASME Division 2, Subpart 3) :",

                options=[

                    "A est dans l'intervalle des courbes",

                    "A dépasse la courbe (à droite)",

                    "A est en dessous de la courbe (à gauche)"

                ]

            )

            if option == "A est dans l'intervalle des courbes":

                B = st.number_input("Valeur de B extraite de la courbe subpart 3 du code ASME division 2 (MPa)",

                                    value=1.0, min_value=0.01, key="B_value_1")

            elif option == "A dépasse la courbe (à droite)":

                st.info("Prolongement horizontal de l'extrémité supérieure de la courbe")

                B = st.number_input(
                    "Valeur de B extraite de la courbe subpart 3 du code ASME division 2 (dernier point de la courbe) (MPa)",

                    value=79.27, min_value=0.01, key="B_value_2")

            else:  # "A est en dessous de la courbe (à gauche)"

                st.info("Prolongement linéaire (méthode itérative), B = A × E / 2")

                # E : module d’élasticité du matériau (à la température de calcul)

                E_s = donnees_etape2.get('E_s', 200000.0)

                B = A * E_s / 2

                st.write(f"B = **{B:.2f} MPa**")

            # Calcul de Ssb = min(S, B)

            S_sb = min(S, B)

            st.success(f"**Ss,b = min(S, B) = min({S:.1f}, {B:.2f}) = {S_sb:.2f} MPa**")

        # === Calculs principaux et affichage résultats ===

        if st.button("Calculer les contraintes membrane virole de l'étape 10"):

            import math

            # Récupération des données nécessaires

            a_0 = coeffs_etape1['a_o']

            rho_s = coeffs_etape1['rho_s']

            a_s = coeffs_etape1['a_s']

            if config != "Configuration D":

                t_s = donnees_etape2['t_s']

                Ds = donnees_etape1['Ds']

            else:

                t_s = donnees_etape2.get('t_s', 10.0)

                Ds = donnees_etape5.get('Gs', 1000.0)

                a_s = Ds / 2

            cas_charges = coeffs_etape5['cas_charges']

            resultats_cas_6 = coeffs_etape6['resultats_cas']

            resultats_cas_10 = {}

            besoin_compression = False

            for cas, valeurs_cas in cas_charges.items():

                Pt_cas = valeurs_cas['Pt']

                Ps_cas = valeurs_cas['Ps']

                P_e_cas = resultats_cas_6[cas]['P_e']

                if t_s > 0 and (Ds + t_s) > 0:

                    terme1 = (a_0 ** 2) / (t_s * (Ds + t_s))

                    terme2 = P_e_cas + (rho_s ** 2 - 1) * (Ps_cas - Pt_cas)

                    terme3 = (a_s ** 2) / (t_s * (Ds + t_s)) * Pt_cas

                    sigma_sm = terme1 * terme2 + terme3

                else:

                    sigma_sm = 0

                if cas in ["Cas 1", "Cas 2", "Cas 3"]:

                    limite_contrainte = S_s_Esw

                    critere_verifie = abs(sigma_sm) <= limite_contrainte

                    type_contrainte = "S × Esw"

                else:

                    limite_contrainte = S_ps_s

                    critere_verifie = abs(sigma_sm) <= limite_contrainte

                    type_contrainte = "Sps,s = 3×S"

                compression_necessaire = sigma_sm < 0

                if compression_necessaire:
                    besoin_compression = True

                # Stockage

                resultats_cas_10[cas] = {

                    'sigma_sm': sigma_sm,

                    'limite_contrainte': limite_contrainte,

                    'critere_verifie': critere_verifie,

                    'type_contrainte': type_contrainte,

                    'compression_necessaire': compression_necessaire,

                    'P_e': P_e_cas,

                    'Pt': Pt_cas,

                    'Ps': Ps_cas

                }

            # === AFFICHAGE DES RÉSULTATS ===

            st.markdown("### ✅ Résultats des contraintes membrane axiale de la virole")

            col1, col2, col3, col4, col5, col6 = st.columns(6)

            with col1:
                st.write("**Cas**")

            with col2:
                st.write("**Pe (MPa)**")

            with col3:
                st.write("**σs,m (MPa)**")

            with col4:
                st.write("**Limite**")

            with col5:
                st.write("**Type**")

            with col6:
                st.write("**Vérifié**")

            tous_verifies = True

            for cas, resultats in resultats_cas_10.items():

                col1, col2, col3, col4, col5, col6 = st.columns(6)

                with col1:
                    st.write(cas)

                with col2:
                    st.write(f"{resultats['P_e']:.4f}")

                with col3:

                    if resultats['sigma_sm'] < 0:

                        st.write(f"**{resultats['sigma_sm']:.2f}**")

                    else:

                        st.write(f"{resultats['sigma_sm']:.2f}")

                with col4:
                    st.write(f"{resultats['limite_contrainte']:.1f}")

                with col5:
                    st.write(resultats['type_contrainte'])

                with col6:

                    if resultats['critere_verifie']:

                        st.write("✅")

                    else:

                        st.write("❌")

                        tous_verifies = False

            # Vérification compression si nécessaire

            if besoin_compression and config != "Configuration D":

                st.markdown("###  Vérification compression longitudinale")

                st.warning("️ Contraintes négatives détectées → Vérification compression requise")

                resultats_compression = {}

                for cas, resultats in resultats_cas_10.items():

                    if resultats['compression_necessaire']:
                        sigma_sm = resultats['sigma_sm']

                        critere_compression_ok = abs(sigma_sm) <= S_sb

                        resultats_compression[cas] = {

                            'sigma_sm': sigma_sm,

                            'S_sb': S_sb,

                            'critere_compression_ok': critere_compression_ok

                        }

                if resultats_compression:

                    col1, col2, col3, col4 = st.columns(4)

                    with col1:
                        st.write("**Cas**")

                    with col2:
                        st.write("**σs,m (MPa)**")

                    with col3:
                        st.write("**Ss,b (MPa)**")

                    with col4:
                        st.write("**Compression OK**")

                    compression_ok = True

                    for cas, res_comp in resultats_compression.items():

                        col1, col2, col3, col4 = st.columns(4)

                        with col1:
                            st.write(cas)

                        with col2:
                            st.write(f"{res_comp['sigma_sm']:.2f}")

                        with col3:
                            st.write(f"{res_comp['S_sb']:.1f}")

                        with col4:

                            if res_comp['critere_compression_ok']:

                                st.write("✅")

                            else:

                                st.write("❌")

                                compression_ok = False

                    if not compression_ok:
                        tous_verifies = False

            # Message de conclusion

            if tous_verifies:

                if config == "Configuration D":

                    st.success("✅ **RÉSULTAT :** Conception de la virole acceptable - PROCÉDURE TERMINÉE")

                    

                else:

                    st.success("✅ **RÉSULTAT :** Conception de la virole acceptable - Passer à l'Étape 11")

            else:

                st.error("❌ **RÉSULTAT :** Reconsidérer la conception de la virole et revenir à l'Étape 1")

            # Section détails de calcul avec expandeur

            with st.expander(" Détails des calculs de l'étape 10"):

                st.markdown("###  Formules utilisées")

                st.markdown("#### Contrainte membrane axiale")

                st.latex(

                    r"\sigma_{s,m} = \frac{a_0^2}{t_s (D_s + t_s)} \left[ P_e + \left( \rho_s^2 - 1 \right) \left( P_s - P_t \right) \right] + \frac{a_s^2}{t_s (D_s + t_s)} P_t")

                st.markdown("#### Critères de vérification")

                st.write("**Cas 1, 2, 3 :** |σs,m| ≤ S × Esw")

                st.write("**Cas 4, 5, 6, 7 :** |σs,m| ≤ Sps,s = 3 × S")

                st.write("**Si σs,m < 0 :** Vérifier |σs,m| ≤ Ss,b")


            # Stockage des données

            st.session_state.donnees_etapes[10] = {

                'S': S,

                'E_sw': E_sw,

                'S_s_Esw': S_s_Esw,

                'S_ps_s': S_ps_s,

                'S_sb': S_sb if config != "Configuration D" else 0,

                'B': B,

                'besoin_compression': besoin_compression

            }

            st.session_state.coefficients_calcules[10] = {

                'resultats_cas': resultats_cas_10,

                'tous_verifies': tous_verifies,

                'resultats_compression': resultats_compression if besoin_compression else {},

                'procedure_terminee': config == "Configuration D" and tous_verifies

            }

            st.success("✅ Étape 10 terminée - Vérification contraintes virole complète")

        # Vérification pour passer à l'étape suivante (seulement si pas Configuration D)

        if 10 in st.session_state.coefficients_calcules:

            if config != "Configuration D":

                if st.button("Passer à l'étape 11"):
                    st.session_state.etape_actuelle = 11

                    st.rerun()

            else:

                st.info(" **Configuration D :** Procédure de calcul terminée !")

                with st.expander(" Récapitulatif final - Configuration D"):

                    st.markdown("### ✅ Toutes les vérifications effectuées")

                    etapes_completees = [

                        "Étape 1: Paramètres géométriques et coefficients",

                        "Étape 2: Coefficients de rigidité",

                        "Étape 3: Coefficients E*/E, ν* et fonctions Kelvin",

                        "Étape 4: Coefficients K, F, φ, Q₁, Qz₁, Qz₂ et U",

                        "Étape 5: Cas de charges et coefficients",

                        "Étape 6: Pressions équivalentes",

                        "Étape 7: Contraintes de flexion",

                        "Étape 8: Contraintes de cisaillement",

                        "Étape 9: Contraintes axiales tubes",

                        "Étape 10: Contraintes membrane virole"

                    ]

                    for etape in etapes_completees:
                        st.write(f"✅ {etape}")

        else:

            st.warning(" Veuillez d'abord calculer toutes les contraintes de l'étape 10 avant de continuer.")



    elif st.session_state.etape_actuelle == 11:

        st.markdown("## Étape 11 : Calcul des contraintes dans la virole et/ou la chambre")

        st.markdown(f"**Configuration choisie :** {st.session_state.configuration_choisie}")

        # Récupération des données des étapes précédentes

        donnees_etape1 = st.session_state.donnees_etapes[1]

        coeffs_etape1 = st.session_state.coefficients_calcules[1]

        donnees_etape2 = st.session_state.donnees_etapes[2]

        coeffs_etape2 = st.session_state.coefficients_calcules[2]

        donnees_etape3 = st.session_state.donnees_etapes[3]

        coeffs_etape3 = st.session_state.coefficients_calcules[3]

        donnees_etape4 = st.session_state.donnees_etapes[4]

        coeffs_etape4 = st.session_state.coefficients_calcules[4]

        donnees_etape5 = st.session_state.donnees_etapes[5]

        coeffs_etape5 = st.session_state.coefficients_calcules[5]

        donnees_etape6 = st.session_state.donnees_etapes[6]

        coeffs_etape6 = st.session_state.coefficients_calcules[6]

        donnees_etape7 = st.session_state.donnees_etapes[7]

        coeffs_etape7 = st.session_state.coefficients_calcules[7]

        config = st.session_state.configuration_choisie

        # Vérification de la configuration

        if config == "Configuration D":

            st.info("**Configuration D :** Cette étape ne s'applique pas. La procédure de calcul est terminée.")

            st.success("✅ **RÉSULTAT :** Procédure de calcul terminée pour la Configuration D.")

            if st.button("Terminer le calcul"):
                
                st.success(
                    " **CALCUL TERMINÉ** - Toutes les vérifications sont complètes pour la Configuration D!")


        else:

            st.markdown("### Paramètres requis pour l'étape 11")

            # Paramètres contraintes admissibles

            col1, col2 = st.columns(2)

            with col1:

                st.markdown("**Contraintes admissibles virole**")

                Ss = st.number_input("Contrainte admissible virole Ss (MPa)",

                                        value=115.0, min_value=1.0, max_value=100000000.0,

                                        help="Contrainte admissible du matériau de la virole")

                SPSs = 3 * Ss

            with col2:

                if config == "Configuration A":

                    st.markdown("**Contraintes admissibles chambre (Config A)**")

                    Sc = st.number_input("Contrainte admissible chambre Sc (MPa)",

                                            value=118.0, min_value=1.0, max_value=1000.0,

                                            help="Contrainte admissible du matériau de la chambre")

                    SPSc = 3*Sc

                else:

                    Sc = SPSc = 0.0

            if st.button("Calculer les contraintes de l'étape 11"):

                import math

                # Récupération des données nécessaires

                # Étape 1

                h = donnees_etape1['h']

                Ds = donnees_etape1.get('Ds', 0)

                Dc = donnees_etape1.get('Dc', 0)

                # Étape 1 - Coefficients

                a_0 = coeffs_etape1['a_o']

                rho_s = coeffs_etape1['rho_s']

                a_s = coeffs_etape1['a_s']

                a_c = coeffs_etape1.get('a_c', 0)

                # Étape 2

                t_s = donnees_etape2.get('t_s', 0)

                E_s = donnees_etape2.get('E_s', 0)

                v_s = donnees_etape2.get('v_s', 0)

                if config == "Configuration A":

                    t_c = donnees_etape2.get('t_c', 0)

                    E_c = donnees_etape2.get('E_c', 0)

                    v_c = donnees_etape2.get('v_c', 0)

                else:

                    t_c = E_c = v_c = 0

                # Étape 2 - Coefficients

                k_s = coeffs_etape2['k_s']

                beta_s = coeffs_etape2['beta_s']

                delta_s = coeffs_etape2['delta_s']

                k_c = coeffs_etape2['k_c']

                beta_c = coeffs_etape2['beta_c']

                delta_c = coeffs_etape2['delta_c']

                # Étape 3

                nu_star = coeffs_etape3['nu_star']

                E_e = donnees_etape3['E_e']

                Z_v = coeffs_etape3['Z_v']

                Z_m = coeffs_etape3['Z_m']

                # Étape 4

                Q_1 = coeffs_etape4['Q_1']

                # Étape 5

                cas_charges = coeffs_etape5['cas_charges']

                P_se = coeffs_etape5['P_se']

                P_ce = coeffs_etape5['P_ce']

                # Étape 6

                resultats_cas_6 = coeffs_etape6['resultats_cas']

                # Étape 7

                resultats_cas_7 = coeffs_etape7['resultats_cas']

                # Calcul des longueurs minimales requises

                longueur_min_virole = 1.8 * math.sqrt(Ds * t_s) if Ds > 0 and t_s > 0 else 0

                longueur_min_chambre = 1.8 * math.sqrt(
                    Dc * t_c) if Dc > 0 and t_c > 0 and config == "Configuration A" else 0

                st.markdown("###  Longueurs minimales requises")

                st.write(f"**Virole :** {longueur_min_virole:.1f} mm")

                if config == "Configuration A":
                    st.write(f"**Chambre :** {longueur_min_chambre:.1f} mm")

                # Stockage des résultats pour chaque cas de charge

                resultats_cas_10 = {}

                for cas, valeurs_cas in cas_charges.items():

                    Pt_cas = valeurs_cas['Pt']

                    Ps_cas = valeurs_cas['Ps']

                    P_e_cas = resultats_cas_6[cas]['P_e']

                    Q_2_cas = resultats_cas_7[cas]['Q_2']

                    # ===== CALCULS VIROLE =====

                    # 1. Contrainte membrane axiale σsm

                    if t_s > 0 and (Ds + t_s) > 0:

                        terme1_sm = (a_0 ** 2) / (t_s * (Ds + t_s)) * (
                                    P_e_cas + ((rho_s ** 2) - 1) * (Ps_cas - Pt_cas))

                        terme2_sm = (a_s ** 2) / (t_s * (Ds + t_s)) * Pt_cas

                        sigma_sm = terme1_sm + terme2_sm

                    else:

                        sigma_sm = 0

                    # 2. Contrainte de flexion axiale σsb

                    if cas in ["Cas 1", "Cas 2", "Cas 3"]:

                        # Cas 1, 2, 3

                        if t_s > 0 and E_e > 0 and h > 0:

                            terme1_sb = beta_s * delta_s * Ps_cas

                            terme2_sb = (6 * (1 - (nu_star ** 2)) / E_e) * ((a_0 ** 3 )/ (h ** 3)) * (
                                        1 + ((h * beta_s) / 2))

                            terme3_sb = (P_e_cas * (Z_v + (Z_m * Q_1))) + ((2 / (a_0 ** 2)) * Z_m * Q_2_cas)

                            sigma_sb = (6 / (t_s ** 2)) * k_s * (terme1_sb + (terme2_sb * terme3_sb))

                        else:

                            sigma_sb = 0


                    else:

                        # Cas 4, 5, 6, 7

                        if t_s > 0 and E_e > 0 and h > 0 and E_s > 0:

                            terme1_sb = beta_s * ((delta_s * Ps_cas) + (((a_s ** 2) / (E_s * t_s)) * P_se))

                            terme2_sb = ((6 * (1 - (nu_star ** 2))) / E_e) * ((a_0 ** 3) / (h ** 3)) * (
                                        1 +( (h * beta_s) / 2))

                            terme3_sb = (P_e_cas * (Z_v + Z_m * Q_1) )+ ((2 / (a_0 ** 2)) * Z_m * Q_2_cas)

                            sigma_sb = (6 / (t_s ** 2)) * k_s * (terme1_sb + (terme2_sb * terme3_sb))

                        else:

                            sigma_sb = 0

                    # 3. Contrainte axiale totale virole

                    sigma_s = abs(sigma_sm) + abs(sigma_sb)

                    # ===== CALCULS CHAMBRE (Configuration A seulement) =====

                    if config == "Configuration A":

                        # 1. Contrainte membrane axiale σcm

                        if t_c > 0 and (Dc + t_c) > 0:

                            sigma_cm = ((a_c ** 2) / (t_c * (Dc + t_c))) * Pt_cas

                        else:

                            sigma_cm = 0

                        # 2. Contrainte de flexion axiale σcb

                        if cas in ["Cas 1", "Cas 2", "Cas 3"]:

                            # Cas 1, 2, 3

                            if t_c > 0 and E_e > 0 and h > 0:

                                terme1_cb = beta_c * delta_c * Pt_cas

                                terme2_cb = ((6 * (1 - (nu_star ** 2))) / E_e) * ((a_0 ** 3) / (h ** 3)) * (
                                            1 +( (h * beta_c )/ 2))

                                terme3_cb = (P_e_cas * (Z_v + (Z_m * Q_1))) + ((2 / (a_0 ** 2)) * Z_m * Q_2_cas)

                                sigma_cb = (6 / (t_c ** 2)) * k_c * (terme1_cb + (terme2_cb * terme3_cb))

                            else:

                                sigma_cb = 0


                        else:

                            # Cas 4, 5, 6, 7

                            if t_c > 0 and E_e > 0 and h > 0 and E_c > 0:

                                terme1_cb = beta_c * ((delta_c * Pt_cas) + ((a_c ** 2) / (E_c * t_c)) * P_ce)

                                terme2_cb = ((6 * (1 - (nu_star ** 2))) / E_e) * ((a_0 ** 3) / (h ** 3)) * (
                                            1 + ((h * beta_c) / 2))

                                terme3_cb = (P_e_cas * (Z_v + (Z_m * Q_1))) + ((2 /( a_0 ** 2)) * Z_m * Q_2_cas)

                                sigma_cb = (6 / (t_c ** 2)) * k_c * (terme1_cb + (terme2_cb * terme3_cb))

                            else:

                                sigma_cb = 0

                        # 3. Contrainte axiale totale chambre

                        sigma_c = abs(sigma_cm) + abs(sigma_cb)

                    else:

                        sigma_cm = sigma_cb = sigma_c = 0

                    # Vérification des critères selon la configuration et le cas de charge

                    if cas in ["Cas 1", "Cas 2", "Cas 3"]:

                        # Cas 1, 2, 3

                        limite_virole = 1.5 * Ss

                        critere_virole = sigma_s <= limite_virole

                        type_limite_virole = "1.5×Ss"

                        if config == "Configuration A":

                            limite_chambre = 1.5 * Sc

                            critere_chambre = sigma_c <= limite_chambre

                            type_limite_chambre = "1.5×Sc"

                        else:

                            limite_chambre = 0

                            critere_chambre = True

                            type_limite_chambre = "N/A"

                    else:

                        # Cas 4, 5, 6, 7

                        limite_virole = SPSs

                        critere_virole = sigma_s <= limite_virole

                        type_limite_virole = "SPSs"

                        if config == "Configuration A":

                            limite_chambre = SPSc

                            critere_chambre = sigma_c <= limite_chambre

                            type_limite_chambre = "SPSc"

                        else:

                            limite_chambre = 0

                            critere_chambre = True

                            type_limite_chambre = "N/A"

                    # Stockage des résultats

                    resultats_cas_10[cas] = {

                        'sigma_sm': sigma_sm,

                        'sigma_sb': sigma_sb,

                        'sigma_s': sigma_s,

                        'sigma_cm': sigma_cm,

                        'sigma_cb': sigma_cb,

                        'sigma_c': sigma_c,

                        'limite_virole': limite_virole,

                        'limite_chambre': limite_chambre,

                        'critere_virole': critere_virole,

                        'critere_chambre': critere_chambre,

                        'type_limite_virole': type_limite_virole,

                        'type_limite_chambre': type_limite_chambre,

                        'P_e': P_e_cas,

                        'Pt': Pt_cas,

                        'Ps': Ps_cas

                    }

                # === AFFICHAGE DES RÉSULTATS ===

                st.markdown("###  Résultats des contraintes dans la virole et/ou chambre")

                # Tableau récapitulatif des résultats par cas

                if config == "Configuration A":

                    col1, col2, col3, col4, col5, col6, col7, col8 = st.columns(8)

                    with col1:
                        st.write("**Cas**")

                    with col2:
                        st.write("**σsm (MPa)**")

                    with col3:
                        st.write("**σsb (MPa)**")

                    with col4:
                        st.write("**σs (MPa)**")

                    with col5:
                        st.write("**σcm (MPa)**")

                    with col6:
                        st.write("**σcb (MPa)**")

                    with col7:
                        st.write("**σc (MPa)**")

                    with col8:
                        st.write("**Statut**")

                else:

                    col1, col2, col3, col4, col5 = st.columns(5)

                    with col1:
                        st.write("**Cas**")

                    with col2:
                        st.write("**σsm (MPa)**")

                    with col3:
                        st.write("**σsb (MPa)**")

                    with col4:
                        st.write("**σs (MPa)**")

                    with col5:
                        st.write("**Statut**")

                # Vérification globale

                conception_acceptable = True

                for cas, resultats in resultats_cas_10.items():

                    if config == "Configuration A":

                        col1, col2, col3, col4, col5, col6, col7, col8 = st.columns(8)

                        with col1:
                            st.write(cas)

                        with col2:
                            st.write(f"{resultats['sigma_sm']:.3f}")

                        with col3:
                            st.write(f"{resultats['sigma_sb']:.3f}")

                        with col4:
                            st.write(f"**{resultats['sigma_s']:.3f}**")

                        with col5:
                            st.write(f"{resultats['sigma_cm']:.3f}")

                        with col6:
                            st.write(f"{resultats['sigma_cb']:.3f}")

                        with col7:
                            st.write(f"**{resultats['sigma_c']:.3f}**")

                        with col8:

                            if resultats['critere_virole'] and resultats['critere_chambre']:

                                st.write("✅")

                            else:

                                st.write("❌")

                                conception_acceptable = False

                    else:

                        col1, col2, col3, col4, col5 = st.columns(5)

                        with col1:
                            st.write(cas)

                        with col2:
                            st.write(f"{resultats['sigma_sm']:.3f}")

                        with col3:
                            st.write(f"{resultats['sigma_sb']:.3f}")

                        with col4:
                            st.write(f"**{resultats['sigma_s']:.3f}**")

                        with col5:

                            if resultats['critere_virole']:

                                st.write("✅")

                            else:

                                st.write("❌")

                                conception_acceptable = False

                # Tableau des limites et vérifications


                # Section détails de calcul avec expandeur

                with st.expander(" Détails des calculs de l'étape 11"):

                    st.markdown("### Formules utilisées")

                    st.markdown("#### Contrainte membrane axiale virole (σsm)")

                    st.latex(
                        r"\sigma_{sm} = \frac{a_0^2}{t_s(D_s + t_s)}\left[P_e + (\rho_s^2 - 1)(P_s - P_t)\right] + \frac{a_s^2}{t_s(D_s + t_s)}P_t")

                    st.markdown("#### Contrainte de flexion axiale virole (σsb)")

                    st.markdown("**Cas 1, 2, 3 :**")

                    st.latex(
                        r"\sigma_{sb} = \frac{6}{t_s^2} \cdot k_s \cdot \left[\beta_s \delta_s P_s + \frac{6(1-v_e^2)}{E_e} \cdot \frac{a_0^3}{h^3} \cdot \left(1 + \frac{h\beta_s}{2}\right) \cdot \left(P_e(Z_v + Z_m Q_1) + \frac{2}{a_0^2}Z_m Q_2\right)\right]")

                    st.markdown("**Cas 4, 5, 6, 7 :**")

                    st.latex(
                        r"\sigma_{sb} = \frac{6}{t_s^2} \cdot k_s \cdot \left[\beta_s\left(\delta_s P_s + \frac{a_s^2}{E_s t_s}P_{se}\right) + \frac{6(1-v_e^2)}{E_e} \cdot \frac{a_0^3}{h^3} \cdot \left(1 + \frac{h\beta_s}{2}\right) \cdot \left(P_e(Z_v + Z_m Q_1) + \frac{2}{a_0^2}Z_m Q_2\right)\right]")

                    if config == "Configuration A":
                        st.markdown("#### Contrainte membrane axiale chambre (σcm)")

                        st.latex(r"\sigma_{cm} = \frac{a_c^2}{t_c(D_c + t_c)} \cdot P_t")

                        st.markdown("#### Contrainte de flexion axiale chambre (σcb)")

                        st.markdown("Formules similaires à la virole avec indices c au lieu de s")

                # Messages de conclusion

                if conception_acceptable:

                    st.success("✅ **RÉSULTAT :** La conception de la virole et de la chambre est acceptable.")

                    st.success(" **PROCÉDURE DE CALCUL TERMINÉE**")

                    if st.button("Terminer le calcul"):
                        
                        st.success(" **CALCUL TERMINÉ** - Toutes les vérifications sont complètes!")

                else:

                    st.error("❌ **RÉSULTAT :** Certaines contraintes dépassent les limites admissibles.")

                    st.warning(
                        " **ACTION REQUISE :** Si lors de la vérification des contraintes dans la plaque tubulaire (tubesheet), certaines contraintes dépassent les limites admissibles, alors le dimensionnement doit être revu.")

                    st.error(
                        " **SOLUTION :** Augmenter l'épaisseur supposée de la plaque tubulaire (h) et retourner à l'étape 1.")

                    if st.button("Recommencer avec une nouvelle épaisseur"):
                        # Reset vers l'étape 1

                        st.session_state.etape_actuelle = 1

                        st.rerun()

                # Stockage des données

                st.session_state.donnees_etapes[11] = {

                    'Ss': Ss,

                    'SPSs': SPSs,

                    'Sc': Sc,

                    'SPSc': SPSc,

                    'longueur_min_virole': longueur_min_virole,

                    'longueur_min_chambre': longueur_min_chambre

                }

                st.session_state.coefficients_calcules[11] = {

                    'resultats_cas': resultats_cas_10,

                    'conception_acceptable': conception_acceptable

                }

                st.success(
                    "✅ Étape 11 terminée - Toutes les contraintes dans la virole et/ou chambre calculées")
   
    if st.session_state.get('etape_actuelle', 0) >= 11:
    
        

        # Solution simple : Bouton de sauvegarde sans complication
        if st.button("💾 Sauvegarder ce calcul", 
                    use_container_width=True, 
                    type="primary"):
            save_current_plaque()
            st.success("✅ **Calcul terminé et sauvegardé !**")

        st.markdown("---") 

        # Statistiques de sauvegarde
        total_plaques = len(st.session_state.get('project_plaques', []))
        st.info(f" Total de plaques calculées : {total_plaques}")

        # Boutons d'action
        col1, col2 = st.columns(2)

        with col1:
            if st.button(" Nouvelle plaque", use_container_width=True, type="primary"):
                add_new_plaque()

        with col2:
            if st.button(" Voir le résumé", use_container_width=True):
                st.session_state.app_state = 'project_summary'
                st.rerun()



def show_virole_completion_options():
    """Affiche les options à la fin du calcul d'une virole"""
    st.markdown("---")
    st.markdown("### Calcul terminé")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("Ajouter une nouvelle virole", use_container_width=True, type="primary"):
            save_current_virole()
            add_new_virole()
    
    with col2:
        if st.button("Voir tous les calculs", use_container_width=True):
            save_current_virole()
            st.session_state.app_state = 'project_summary'
            st.rerun()
    
    with col3:
        if st.button("Générer note de calcul", use_container_width=True):
            save_current_virole()
            st.session_state.app_state = 'calculation_report'
            st.rerun()

def show_tube_completion_options():
    """Affiche les options à la fin du calcul d'un tube"""
    st.markdown("---")
    st.markdown("### Calcul terminé")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("Ajouter un nouveau tube", use_container_width=True, type="primary"):
            save_current_tube()
            add_new_tube()
    
    with col2:
        if st.button("Voir tous les calculs", use_container_width=True):
            save_current_tube()
            st.session_state.app_state = 'project_summary'
            st.rerun()
    
    with col3:
        if st.button("Générer note de calcul", use_container_width=True):
            save_current_tube()
            st.session_state.app_state = 'calculation_report'
            st.rerun()


# ================================
# INTERFACE DE RÉSUMÉ DE PROJET
# ================================

def project_summary():
    """Affiche le résumé de tous les calculs"""
    force_initialize_session_state()
    
    st.markdown("""
    <div class="step-header">
        <h2>Résumé du Projet</h2>
        <p>Vue d'ensemble de tous les calculs effectués</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Statistiques - CORRECTION : Accès sécurisé et inclusion des plaques
    virole_count = len(st.session_state.get('project_viroles', []))  # CORRECTION
    tube_count = len(st.session_state.get('project_tubes', []))      # CORRECTION
    fond_count = len(st.session_state.get('project_fonds', []))      # CORRECTION
    plaque_count = len(st.session_state.get('project_plaques', []))  # AJOUT
    total_count = virole_count + tube_count + fond_count + plaque_count  # CORRECTION
    
    if total_count == 0:
        st.info("Aucun calcul effectué pour le moment.")
        
        col1, col2, col3, col4 = st.columns(4)  # CORRECTION : 4 colonnes
        with col1:
            if st.button("Calculer virole", use_container_width=True, type="primary"):
                add_new_virole()
        with col2:
            if st.button("Calculer tube", use_container_width=True, type="primary"):
                add_new_tube()
        with col3:
            if st.button("Calculer fond", use_container_width=True, type="primary"):
                add_new_fond()
        with col4:  # AJOUT
            if st.button("Calculer plaque", use_container_width=True, type="primary"):
                add_new_plaque()
        return
    
    # Affichage des statistiques - CORRECTION : 5 colonnes avec plaques
    col1, col2, col3, col4, col5 = st.columns(5)  # CORRECTION
    with col1:
        st.metric("Total", total_count)
    with col2:
        st.metric("Viroles", virole_count)
    with col3:
        st.metric("Tubes", tube_count)
    with col4:
        st.metric("Fonds", fond_count)
    with col5:  # AJOUT
        st.metric("Plaques", plaque_count)
    
    # Affichage des viroles - CORRECTION : Accès sécurisé
    if st.session_state.get('project_viroles', []):  # CORRECTION
        st.markdown("## Viroles Calculées")
        for i, virole in enumerate(st.session_state.project_viroles):
            with st.expander(f"{virole['name']} - {virole['type']}", expanded=False):
                display_virole_summary(virole, i)
    
    # Affichage des tubes - CORRECTION : Accès sécurisé
    if st.session_state.get('project_tubes', []):  # CORRECTION
        st.markdown("## Tubes Calculés")
        for i, tube in enumerate(st.session_state.project_tubes):
            with st.expander(f"{tube['name']} - {tube['count']} tubes", expanded=False):
                display_tube_summary(tube, i)
    
    # Affichage des fonds - CORRECTION : Accès sécurisé
    if st.session_state.get('project_fonds', []):  # CORRECTION
        st.markdown("## Fonds Calculés")
        for i, fond in enumerate(st.session_state.project_fonds):
            with st.expander(f"{fond['name']} - {fond['type']}", expanded=False):
                display_fond_summary(fond, i)
    
    # Affichage des plaques
    if st.session_state.get('project_plaques', []):
        st.markdown("## Plaques Tubulaires Calculées")
        for i, plaque in enumerate(st.session_state.project_plaques):
            with st.expander(f"{plaque['name']} - {plaque['type']}", expanded=False):
                display_plaque_summary(plaque, i)   
    
    # Boutons d'action
    st.markdown("---")
    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        if st.button("Ajouter une virole", use_container_width=True, type="primary"):
            add_new_virole()

    with col2:
        if st.button("Ajouter un tube", use_container_width=True, type="primary"):
            add_new_tube()

    with col3:
        if st.button("Ajouter un fond", use_container_width=True, type="primary"):
            add_new_fond()

    with col4:
        if st.button("Ajouter une plaque", use_container_width=True, type="primary"):
            add_new_plaque()

    with col5:
        if st.button("Retour accueil", use_container_width=True):  # CORRECTION
            st.session_state.app_state = 'intro'
            st.rerun()

def display_virole_summary(virole, index):
    """Affiche le résumé d'une virole"""
    col1, col2 = st.columns([3, 1])
    
    with col1:
        st.write(f"**Type :** {virole['type']}")
        st.write(f"**Calculé le :** {virole['timestamp']}")
        
        # Résumé des résultats
        if virole['results'].get('internal'):
            internal = virole['results']['internal']
            if virole['type'] == "Virole Cylindrique":
                t_req = internal.get('t_min_required', 0)
                if t_req > 0:
                    st.write(f"**Épaisseur interne :** {t_req:.2f} mm")
            else:
                t_req = internal.get('t_required', 0)
                if t_req > 0:
                    st.write(f"**Épaisseur interne :** {t_req:.2f} mm")
        
        if virole['results'].get('external', {}).get('final_verification_complete'):
            external = virole['results']['external']
            pa_final = external.get('Pa_final', 0)
            if pa_final > 0:
                st.write(f"**Pression admissible :** {pa_final:.4f} MPa")
                status = "CONFORME" if external.get('pressure_ok') else "NON CONFORME"
                st.write(f"**Status :** {status}")
    
    with col2:
        if st.button("Supprimer", key=f"del_virole_{index}", type="secondary"):
            st.session_state.project_viroles.pop(index)
            st.success(f"Virole '{virole['name']}' supprimée")
            st.rerun()

def display_tube_summary(tube, index):
    """Affiche le résumé d'un tube"""
    col1, col2 = st.columns([3, 1])
    
    with col1:
        st.write(f"**Nombre de tubes :** {tube['count']}")
        st.write(f"**Calculé le :** {tube['timestamp']}")
        
        # Résumé des résultats
        if tube['results'].get('internal'):
            internal = tube['results']['internal']
            t_req = internal.get('t_min_required', 0)
            if t_req > 0:
                st.write(f"**Épaisseur interne :** {t_req:.2f} mm")
        
        if tube['results'].get('external', {}).get('final_verification_complete'):
            external = tube['results']['external']
            pa_final = external.get('Pa_final', 0)
            if pa_final > 0:
                st.write(f"**Pression admissible :** {pa_final:.4f} MPa")
                status = "CONFORME" if external.get('pressure_ok') else "NON CONFORME"
                st.write(f"**Status :** {status}")
    
    with col2:
        if st.button("Supprimer", key=f"del_tube_{index}", type="secondary"):
            st.session_state.project_tubes.pop(index)
            st.success(f"Tube '{tube['name']}' supprimé")
            st.rerun()

def display_fond_summary(fond, index):
    """Affiche le résumé d'un fond"""
    col1, col2 = st.columns([3, 1])
    
    with col1:
        st.write(f"**Type :** {fond['type']}")
        st.write(f"**Calculé le :** {fond['timestamp']}")
        
        # Vérifier les résultats plus robustement
        results = fond.get('results', {})
        if results and results.get('t_min_final'):
            t_final = results['t_min_final']
            st.write(f"**Épaisseur finale :** {t_final:.2f} mm")
            st.write(f"**Status :** CALCULÉ")
        else:
            st.write(f"**Status :** INCOMPLET")
    
    with col2:
        if st.button("Supprimer", key=f"del_fond_{index}", type="secondary"):
            st.session_state.project_fonds.pop(index)
            st.success(f"Fond '{fond['name']}' supprimé")
            st.rerun()

def display_plaque_summary(plaque, index):
    """Affiche le résumé d'une plaque (modifié pour supporter U-tube)"""
    plaque_type = plaque.get('type', 'Type inconnu')
    is_utube = "U-tube" in plaque_type
    
    col1, col2, col3 = st.columns([3, 1, 1])
    
    with col1:
       
        # Résumé des résultats
        results = plaque.get('results', {})
        if results.get('configuration_choisie'):
            st.write(f"**Configuration :** {results['configuration_choisie']}")
        
        etape_actuelle = results.get('etape_actuelle', 0)
        etapes_completees = len(results.get('coefficients_calcules', {}))
        max_etapes = 12 if is_utube else 11
        
        st.write(f"**Progression :** {etapes_completees}/{max_etapes} étapes")
        
        # Statut avec logique spécifique
        if is_utube:
            # Logique pour U-tube
            if etape_actuelle >= 8:
                config = results.get('configuration_choisie', '').lower()
                if config == 'd' and etape_actuelle >= 9:
                    st.write("**Status :**TERMINÉ (Config D)")
                elif config != 'd' and etape_actuelle >= 10:
                    st.write("**Status :**TERMINÉ")
                else:
                    st.write(f"**Status :**EN COURS (étape {etape_actuelle + 1})")
            else:
                st.write(f"**Status :** EN COURS (étape {etape_actuelle + 1})")
        else:
            # Logique pour plaque fixe
            if etape_actuelle >= 11:
                st.write("**Status :**TERMINÉ")
            else:
                st.write(f"**Status :**EN COURS (étape {etape_actuelle + 1})")
    
    with col2:
        if st.button("Rapport", key=f"report_plaque_{index}", type="secondary"):
            st.session_state[f'show_report_{index}'] = True
            st.rerun()
    
    with col3:
        if st.button("Supprimer", key=f"del_plaque_{index}", type="secondary"):
            st.session_state.project_plaques.pop(index)
            st.success(f"Plaque '{plaque['name']}' supprimée")
            st.rerun()

    # Afficher le rapport si demandé
    if st.session_state.get(f'show_report_{index}', False):
        st.markdown("---")
        with st.expander(f"Rapport détaillé - {plaque['name']}", expanded=True):
            generate_plaque_report(results, plaque_type)
        
        if st.button("Fermer le rapport", key=f"close_report_{index}"):
            st.session_state[f'show_report_{index}'] = False
            st.rerun()




# ================================
# GÉNÉRATION DE RAPPORTS
# ================================
def generate_calculation_report():
    """Génère la note de calcul complète"""
    force_initialize_session_state()
    
    st.markdown("# NOTE DE CALCUL")
    
    # En-tête avec informations projet
    col1, col2 = st.columns([1, 3])
    
    with col2:
        st.markdown("## DIMENSIONNEMENT ASME")
        st.markdown("**ASME Section VIII Division 1**")
        
        # Informations projet
        project_name = st.session_state.get('project_name', 'Projet ASME')
        client_name = st.session_state.get('client_name', 'Non spécifié')
        engineer = st.session_state.get('engineer', 'Non spécifié')
        date = datetime.now().strftime("%d/%m/%Y")
        
        st.markdown(f"""
        **Projet :** {project_name}  
        **Client :** {client_name}  
        **Ingénieur :** {engineer}  
        **Date :** {date}
        """)
    
    st.markdown("---")
    
    # Sections pour chaque type de composant
    project_viroles = st.session_state.get('project_viroles', [])
    if project_viroles:
        st.markdown("## CALCULS DES VIROLES")
        for i, virole in enumerate(project_viroles):
            st.markdown(f"### {i+1}. {virole['name']}")
            st.markdown(f"**Type :** {virole['type']}")
            
            # Générer le rapport selon le type
            if virole['type'] == "Virole Cylindrique":
                generate_cylindrical_virole_report(virole['results'])
            else:
                generate_conical_virole_report(virole['results'])
            
            st.markdown("---")
    
    project_tubes = st.session_state.get('project_tubes', [])
    if project_tubes:
        st.markdown("## CALCULS DES TUBES")
        for i, tube in enumerate(project_tubes):
            st.markdown(f"### {i+1}. {tube['name']}")
            generate_tube_report(tube['results'], tube['count'])
            st.markdown("---")
    
    project_fonds = st.session_state.get('project_fonds', [])
    if project_fonds:
        st.markdown("## CALCULS DES FONDS")
        for i, fond in enumerate(project_fonds):
            st.markdown(f"### {i+1}. {fond['name']}")
            generate_fond_report(fond['results'], fond['type'])
            st.markdown("---")

    # MODIFICATION ICI - utilisation de .get() au lieu d'accès direct
    project_plaques = st.session_state.get('project_plaques', [])
    if project_plaques:
        st.markdown("## CALCULS DES PLAQUES TUBULAIRES")
        for i, plaque in enumerate(project_plaques):
            st.markdown(f"### {i+1}. {plaque['name']}")
            
            # Déterminer le type de plaque et utiliser la fonction appropriée
            if 'U-tube' in plaque.get('type', ''):
                # Pour les plaques U-tube, utiliser la fonction spécialisée
                generate_plaque_report(plaque['results'], plaque['type'])
            else:
                # Pour les plaques fixes, utiliser la fonction existante
                generate_plaque_report(plaque['results'], plaque['type'])
            
            st.markdown("---")
    
    # Si aucun calcul
    if not any([project_viroles, project_tubes, project_fonds, project_plaques]):
        st.info("Aucun calcul à reporter")
    
    # Bouton de retour
    if st.button("Retour", use_container_width=True):
        st.session_state.app_state = 'project_summary'
        st.rerun()



def generate_cylindrical_virole_report(results):
    """Génère le rapport pour une virole cylindrique"""
    internal = results.get('internal', {})
    external = results.get('external', {})
    
    # Calcul pression interne
    if internal:
        st.markdown("#### Calcul sous Pression Interne (UG-27)")
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"""
            **Paramètres :**
            - Pression : {internal.get('P', 'N/A')} MPa
            - Rayon : {internal.get('R', 'N/A')} mm
            - Contrainte admissible : {internal.get('S', 'N/A')} MPa
            """)
        
        with col2:
            st.markdown(f"""
            **Résultats :**
            - Épaisseur circonférentielle : {internal.get('t_circ', 0):.2f} mm
            - Épaisseur longitudinale : {internal.get('t_long', 0):.2f} mm
            - **Épaisseur requise : {internal.get('t_min_required', 0):.2f} mm**
            """)
    
    # Calcul pression externe
    if external.get('final_verification_complete'):
        st.markdown("#### Calcul sous Pression Externe (UG-28)")
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"""
            **Paramètres :**
            - Pression externe : {external.get('P_ext', 'N/A')} MPa
            - Do/t : {external.get('Do_over_t', 0):.2f}
            - Facteur A : {external.get('A_factor', 0):.6f}
            """)
        
        with col2:
            st.markdown(f"""
            **Résultats :**
            - Pression admissible : {external.get('Pa_final', 0):.4f} MPa
            - Méthode : {external.get('method_used', 'N/A')}
            - **Status : {'CONFORME' if external.get('pressure_ok') else 'NON CONFORME'}**
            """)

def generate_conical_virole_report(results):
    """Génère le rapport pour une virole conique"""
    internal = results.get('internal', {})
    external = results.get('external', {})
    
    # Calcul pression interne
    if internal:
        st.markdown("#### Calcul sous Pression Interne (UG-32e)")
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"""
            **Paramètres :**
            - Pression : {internal.get('P', 'N/A')} MPa
            - DLi (grand diamètre) : {internal.get('DLi', 'N/A')} mm
            - Dsi (petit diamètre) : {internal.get('Dsi', 'N/A')} mm
            - Angle α : {internal.get('alpha', 0):.2f}°
            """)
        
        with col2:
            st.markdown(f"""
            **Résultats :**
            - **Épaisseur requise : {internal.get('t_required', 0):.2f} mm**
            - cos(α) : {internal.get('cos_alpha', 0):.4f}
            """)
    
    # Calcul pression externe
    if external.get('final_verification_complete'):
        st.markdown("#### Calcul sous Pression Externe")
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"""
            **Paramètres équivalents :**
            - Le/DL : {external.get('Le_over_DL_clamped', 0):.4f}
            - DL/te : {external.get('DL_over_te', 0):.2f}
            - Facteur A : {external.get('A_factor', 0):.6f}
            """)
        
        with col2:
            st.markdown(f"""
            **Résultats :**
            - Pression admissible : {external.get('Pa_final', 0):.4f} MPa
            - **Status : {'CONFORME' if external.get('pressure_ok') else 'NON CONFORME'}**
            """)

def generate_tube_report(results, tube_count):
    """Génère le rapport pour un tube"""
    internal = results.get('internal', {})
    external = results.get('external', {})
    
    # Calcul pression interne
    if internal:
        st.markdown("#### Calcul sous Pression Interne (UG-27)")
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"""
            **Paramètres :**
            - Pression : {internal.get('P', 'N/A')} MPa
            - Rayon : {internal.get('R', 'N/A')} mm
            - Contrainte admissible : {internal.get('S', 'N/A')} MPa
            - Nombre de tubes : {tube_count}
            """)
        
        with col2:
            st.markdown(f"""
            **Résultats :**
            - Épaisseur circonférentielle : {internal.get('t_circ', 0):.2f} mm
            - Épaisseur longitudinale : {internal.get('t_long', 0):.2f} mm
            - **Épaisseur requise : {internal.get('t_min_required', 0):.2f} mm**
            - **Appliqué à {tube_count} tubes identiques**
            """)
    
    # Calcul pression externe
    if external.get('final_verification_complete'):
        st.markdown("#### Calcul sous Pression Externe (UG-28)")
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"""
            **Paramètres :**
            - Pression externe : {external.get('P_ext', 'N/A')} MPa
            - Do/t : {external.get('Do_over_t', 0):.2f}
            - Facteur A : {external.get('A_factor', 0):.6f}
            - Nombre de tubes : {tube_count}
            """)
        
        with col2:
            st.markdown(f"""
            **Résultats :**
            - Pression admissible : {external.get('Pa_final', 0):.4f} MPa
            - Méthode : {external.get('method_used', 'N/A')}
            - **Status : {'CONFORME' if external.get('pressure_ok') else 'NON CONFORME'}**
            - **Valable pour les {tube_count} tubes**
            """)

def generate_fond_report(results, fond_type):
    """Génère le rapport pour un fond"""
    
    if fond_type == "Fond elliptique":
        st.markdown("#### Calcul Fond Elliptique")
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"""
            **Paramètres :**
            - Pression interne : {results.get('P', 'N/A')} MPa
            - Diamètre : {results.get('D', 'N/A')} mm
            - Contrainte admissible : {results.get('S', 'N/A')} MPa
            """)
        
        with col2:
            st.markdown(f"""
            **Résultats :**
            - Épaisseur face concave : {results.get('t_min_concave', 0):.2f} mm
            - Épaisseur face convexe : {results.get('t_min_convexe', 0):.2f} mm
            - **Épaisseur finale : {results.get('t_min_final', 0):.2f} mm**
            """)
    
    elif fond_type == "Fond torisphérique":
        st.markdown("#### Calcul Fond Torisphérique")
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"""
            **Paramètres :**
            - Pression interne : {results.get('P', 'N/A')} MPa
            - Rayon calotte : {results.get('R', 'N/A')} mm
            - Rayon raccordement : {results.get('r', 'N/A')} mm
            """)
        
        with col2:
            st.markdown(f"""
            **Résultats :**
            - Facteur M : {results.get('M', 0):.4f}
            - **Épaisseur finale : {results.get('t_min_final', 0):.2f} mm**
            """)
    
    elif fond_type == "Fond hémisphérique":
        st.markdown("#### Calcul Fond Hémisphérique")
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"""
            **Paramètres :**
            - Pression interne : {results.get('P', 'N/A')} MPa
            - Rayon : {results.get('L', 'N/A')} mm
            - Contrainte admissible : {results.get('S', 'N/A')} MPa
            """)
        
        with col2:
            st.markdown(f"""
            **Résultats :**
            - **Épaisseur finale : {results.get('t_min_final', 0):.2f} mm**
            """)
            
            # Affichage du statut de vérification des conditions
            if 'conditions_verified' in results:
                if results['conditions_verified']:
                    st.success("Conditions ASME vérifiées")
                else:
                    st.warning("Conditions ASME non vérifiées")
    
    elif fond_type == "Fond plat":
        st.markdown("#### Calcul Fond Plat")
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"""
            **Paramètres :**
            - Configuration : {results.get('config', 'N/A')}
            - Pression interne : {results.get('P', 'N/A')} MPa
            - Diamètre d : {results.get('d', 'N/A')} mm
            """)
        
        with col2:
            st.markdown(f"""
            **Résultats :**
            - Facteur C : {results.get('C', 'N/A')}
            - **Épaisseur finale : {results.get('t_min_final', 0):.2f} mm**
            """)

def generate_plaque_report(results, plaque_type):
    """Génère le rapport détaillé pour une plaque (fixe ou U-tube)"""
    st.markdown("#### Calcul Plaque Tubulaire - Rapport Détaillé")
    
    # Détection du type de plaque
    is_utube = "U-tube" in plaque_type
    max_etapes = 12 if is_utube else 11
    
    # Section 1: Informations générales
    st.markdown("---")
    st.markdown("### *Informations Générales*")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"""
            **Type de plaque :** {plaque_type}  
            **Configuration :** {results.get('configuration_choisie', 'Non définie')}  
            **Étape actuelle :** {results.get('etape_actuelle', 0)}/{max_etapes}
            """)

    with col2:
        etapes_completees = len(results.get('coefficients_calcules', {}))
        status_text = "TERMINÉ" if results.get('etape_actuelle', 0) >= (max_etapes - 1) else "EN COURS"
        status_icon = "" if results.get('etape_actuelle', 0) >= (max_etapes - 1) else "🔄"

        st.markdown(f"""
            **Étapes complétées :** {etapes_completees}/{max_etapes}  
            **Statut :** {status_icon} {status_text}
            """)

    # Section 2: Épaisseur de la plaque
    st.markdown("---")
    st.markdown("###  *Épaisseur de la Plaque*")

    donnees_etapes = results.get('donnees_etapes', {})
    epaisseur_h = None

    if 1 in donnees_etapes:
        epaisseur_h = donnees_etapes[1].get('h')

    if epaisseur_h:
        col1, col2 = st.columns(2)
        with col1:
            st.info(f"**Épaisseur plaque tubulaire (h) :** {epaisseur_h} mm")
        with col2:
            if results.get('epaisseur_verifiee', False):
                st.success("**Épaisseur VÉRIFIÉE**")
            else:
                st.warning("**Épaisseur EN COURS DE VÉRIFICATION**")
    else:
        st.warning("Épaisseur non définie - Étape 1 non complétée")

    # Section 3: Configuration spécifique
    st.markdown("---")
    st.markdown("### *Configuration Spécifique*")
    
    config = results.get('configuration_choisie', '')
    if config:
        if is_utube:
            st.info(f"**Configuration U-tube :** {config}")
            if config.lower() == 'd':
                st.warning("Configuration D : Étapes de vérification viroles/calandres non applicables")
        else:
            st.info(f"**Configuration plaque fixe :** {config}")

    # Section 4: Détails des calculs par phases
    st.markdown("---")
    st.markdown("### *Détails des Calculs*")

    coefficients = results.get('coefficients_calcules', {})

    # Phase 1: Calculs géométriques et coefficients (étapes 1-6)
    st.markdown("####*Phase 1: Calculs Géométriques et Coefficients (Étapes 1-6)*")
    
    etapes_phase1 = [1, 2, 3, 4, 5, 6] if not is_utube else [1, 2, 3, 5, 6]  # Pas d'étape 4 pour U-tube
    if is_utube:
        etapes_phase1 = [1, 2, 3, 5, 6]  # U-tube n'a pas toujours la même séquence
    
    for etape in etapes_phase1:
        if etape in coefficients:
            st.success(f"**Étape {etape}** : Coefficients calculés")
        else:
            st.error(f"**Étape {etape}** : Non calculée")

    # Phase 2: Vérifications de résistance (étapes 7+)
    st.markdown("####*Phase 2: Vérifications de Résistance*")

    # Pour U-tube, les étapes de vérification commencent différemment
    if is_utube:
        # Vérifications spécifiques U-tube
        etapes_verification_utube = {
            7: "Moments de flexion maximaux",
            8: "Contraintes de flexion de la plaque tubulaire", 
            9: "Cisaillement UHX-12.5.9",
            10: "Contraintes virole/calandre UHX-12.5.10",
            11: "Reconsidération du design (si nécessaire)"
        }
        
        for etape, description in etapes_verification_utube.items():
            if etape in coefficients:
                coeffs = coefficients[etape]
                
                # Logique spécifique pour chaque étape U-tube
                if etape == 8:  # Contraintes de flexion
                    validation_ok = coeffs.get('validation_ok', False)
                    if validation_ok:
                        st.success(f"**Étape {etape}** : {description} - VÉRIFIÉES")
                    else:
                        st.error(f"**Étape {etape}** : {description} - NON VÉRIFIÉES")
                        
                elif etape == 9:  # Cisaillement
                    resultat_global = coeffs.get('resultat_global', '')
                    if 'ACCEPTÉS' in resultat_global:
                        st.success(f"**Étape {etape}** : {description} - VÉRIFIÉES")
                    else:
                        st.error(f"**Étape {etape}** : {description} - NON VÉRIFIÉES")
                        
                elif etape == 10:  # Contraintes virole/calandre
                    tous_acceptes = coeffs.get('tous_acceptes', False)
                    if tous_acceptes:
                        st.success(f"**Étape {etape}** : {description} - VÉRIFIÉES")
                    else:
                        st.error(f"**Étape {etape}** : {description} - NON VÉRIFIÉES")
                        
                else:
                    st.success(f"**Étape {etape}** : {description} - Calculée")
            else:
                st.error(f"**Étape {etape}** : {description} - Non calculée")
    
    else:
        # Vérifications pour plaque fixe (code existant)
        etapes_verification = {
            7: "Contraintes de flexion",
            8: "Contraintes de cisaillement", 
            9: "Contraintes axiales tubes",
            10: "Contraintes membrane virole",
            11: "Contraintes virole/chambre totales"
        }
        
        for etape, description in etapes_verification.items():
            if etape in coefficients:
                coeffs = coefficients[etape]
                tous_verifies = coeffs.get('tous_verifies', False)
                
                if etape == 11:
                    conception_acceptable = coeffs.get('conception_acceptable', False)
                    config = results.get('configuration_choisie', '')
                    
                    if config == "Configuration D":
                        st.info(f"ℹ**Étape {etape}** : {description} - Non applicable (Configuration D)")
                    elif conception_acceptable:
                        st.success(f"**Étape {etape}** : {description} - VÉRIFIÉES")
                    else:
                        st.error(f"**Étape {etape}** : {description} - NON VÉRIFIÉES")
                
                elif tous_verifies:
                    st.success(f"**Étape {etape}** : {description} - VÉRIFIÉES")
                else:
                    st.error(f"**Étape {etape}** : {description} - NON VÉRIFIÉES")
            else:
                st.error(f"**Étape {etape}** : {description} - Non calculée")

    # Section 5: Conclusion finale
    st.markdown("---")
    st.markdown("###*Conclusion Finale*")

    # Déterminer le statut global
    etape_actuelle = results.get('etape_actuelle', 0)
    etapes_completees = len(coefficients)
    
    if is_utube:
        # Logique pour U-tube
        if etape_actuelle >= 8 and 8 in coefficients:
            validation_flexion = coefficients[8].get('validation_ok', False)
            if validation_flexion:
                if etape_actuelle >= 10:
                    # Vérifier selon la configuration
                    config = results.get('configuration_choisie', '').lower()
                    if config == 'd':
                        # Configuration d : terminé après étape 9
                        if 9 in coefficients and 'ACCEPTÉS' in coefficients[9].get('resultat_global', ''):
                            st.success(" **CONCEPTION U-TUBE VALIDÉE** : Toutes les vérifications sont satisfaites (Configuration d)")
                        else:
                            st.error("**CONCEPTION U-TUBE NON VALIDÉE** : Vérifications cisaillement non satisfaites")
                    else:
                        # Autres configurations : vérifier étape 10
                        if 10 in coefficients and coefficients[10].get('tous_acceptes', False):
                            st.success("**CONCEPTION U-TUBE VALIDÉE** : Toutes les vérifications sont satisfaites")
                        else:
                            st.error("**CONCEPTION U-TUBE NON VALIDÉE** : Vérifications viroles/calandres non satisfaites")
                else:
                    st.warning("**CALCUL U-TUBE EN COURS** : Vérifications supplémentaires nécessaires")
            else:
                st.error("**CONCEPTION U-TUBE NON VALIDÉE** : Contraintes de flexion dépassent les limites")
        else:
            st.warning("**CALCUL U-TUBE EN COURS** : Vérifications de base non terminées")
    
    else:
        # Logique existante pour plaque fixe
        if etapes_completees >= 11 and etape_actuelle >= 11:
            # Vérifier toutes les étapes de validation
            toutes_validees = True
            for etape in range(7, 12):
                if etape in coefficients:
                    if etape == 11:
                        config = results.get('configuration_choisie', '')
                        if config != "Configuration D":
                            if not coefficients[etape].get('conception_acceptable', False):
                                toutes_validees = False
                    else:
                        if not coefficients[etape].get('tous_verifies', False):
                            toutes_validees = False
                else:
                    toutes_validees = False
            
            if toutes_validees:
                st.success("**CONCEPTION FIXE VALIDÉE** : Toutes les vérifications sont satisfaites")
            else:
                st.error("**CONCEPTION FIXE NON VALIDÉE** : Certaines vérifications ne sont pas satisfaites")
        else:
            st.warning("**CALCUL FIXE EN COURS** : Calcul non terminé")

    # Recommandations si nécessaire
    epaisseur_text = f" (h = {epaisseur_h} mm)" if epaisseur_h else ""
    st.markdown("#### *Recommandations :*")
    st.write(f"• Épaisseur actuelle{epaisseur_text}")
    
    if etape_actuelle < (max_etapes - 1):
        st.write("• Compléter toutes les étapes de calcul")
    
    
# ================================
# FONCTIONS UTILITAIRES
# ================================

def detect_fond_type(Di, h, De, r_raccordement):
    """Détecte intelligemment le type de fond basé sur les dimensions"""
    detection_scores = {}
    
    # Test fond elliptique (h ≈ Di/4)
    elliptique_ratio = abs(h - Di/4) / (Di/4)
    if elliptique_ratio < 0.05:  # 5% de tolérance
        detection_scores["Fond elliptique"] = 0.95 - elliptique_ratio
    elif elliptique_ratio < 0.15:  # 15% de tolérance
        detection_scores["Fond elliptique"] = 0.7 - elliptique_ratio
    
    # Test fond torisphérique
    # Condition 1: r ≈ 0.06 * R_calotte
    R_calotte = De  # Approximation
    torispherique_r_ratio = abs(r_raccordement - 0.06 * R_calotte) / (0.06 * R_calotte)
    
    if torispherique_r_ratio < 0.1 and abs(R_calotte - De) < De * 0.05:
        detection_scores["Fond torisphérique"] = 0.9 - torispherique_r_ratio
    
    # Test fond hémisphérique (R ≈ Di/2)
    hemispherique_ratio = abs(R_calotte - Di/2) / (Di/2)
    if hemispherique_ratio < 0.1:
        detection_scores["Fond hémisphérique"] = 0.85 - hemispherique_ratio
    
    # Test fond plat (h très petit par rapport à Di)
    if h/Di < 0.05:
        detection_scores["Fond plat"] = 0.8
    
    # Retourner le type avec le meilleur score
    if detection_scores:
        best_type = max(detection_scores, key=detection_scores.get)
        confidence = detection_scores[best_type]
        return best_type
    else:
        return "Fond plat"

def reset_project_completely():
    """Réinitialise complètement le projet"""
    
    # Identifier toutes les clés à supprimer
    keys_to_delete = []
    
    # Préfixes des clés projet
    project_prefixes = [
        'project_',      # Données du projet
        'virole_',       # États viroles
        'tube_',         # États tubes
        'fond_',         # États fonds
        'conique_',      # États viroles coniques
        'external_',     # États pression externe
        'stored_',       # Données stockées
        'current_',      # Index actuels
        'detect_',       # Détection automatique
        'show_reset_',   # États de confirmation
        'temp_',         # Données temporaires
        'calc_',         # États de calcul
        'step_'          # États d'étapes
    ]
    
    # Identifier les clés à supprimer
    for key in list(st.session_state.keys()):
        for prefix in project_prefixes:
            if key.startswith(prefix):
                keys_to_delete.append(key)
                break
    
    # Ajouter des clés spécifiques
    specific_keys = [
        'app_state',
        'fond_counter',
        'virole_counter', 
        'tube_counter',
        'global_counter'
    ]
    
    for key in specific_keys:
        if key in st.session_state:
            keys_to_delete.append(key)
    
    # AJOUT : Ajouter les clés des plaques spécifiquement
    plaque_keys = ['project_plaques', 'plaque_counter']
    for key in plaque_keys:
        if key in st.session_state:
            keys_to_delete.append(key)
    
    # Supprimer toutes les clés identifiées
    for key in keys_to_delete:
        if key in st.session_state:
            del st.session_state[key]
    
    # Réinitialiser les valeurs par défaut
    force_initialize_session_state()

def safe_calculation_wrapper(calc_function, error_message="Erreur de calcul"):
   
    try:
        return calc_function()
    except ZeroDivisionError:
        st.error("Erreur: Division par zéro détectée. Vérifiez vos paramètres d'entrée.")
        return None
    except ValueError as e:
        st.error(f"Erreur de valeur: {str(e)}")
        return None
    except Exception as e:
        st.error(f"{error_message}: {str(e)}")
        return None

# ================================
# FONCTION PRINCIPALE ET NAVIGATION
# ================================

def main():
    """Fonction principale de l'application"""
    
    # BOUTON D'URGENCE pour revenir à l'accueil
    with st.sidebar:
        st.markdown("### Debug")
        st.write(f"État actuel: {st.session_state.get('app_state', 'undefined')}")
        
        if st.button(" FORCER RETOUR ACCUEIL", type="primary"):
            st.session_state.app_state = 'intro'
            st.rerun()
            
        if st.button(" RESET COMPLET"):
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            safe_initialize_session()
            st.rerun()
    
    # S'assurer de l'initialisation au début
    safe_initialize_session()
    
    # Debug : vérifier l'état
    st.sidebar.write(f"État actuel: {st.session_state.get('app_state', 'undefined')}")
    
    try:
        if st.session_state.app_state == 'intro':
            show_app_intro()
        
        elif st.session_state.app_state == 'fond_config':
            st.success("Redirection réussie vers fond_config")  # Debug temporaire
            fond_configuration()
        
        elif st.session_state.app_state == 'fond_calculation':
            fond_calculation_interface()
        
        elif st.session_state.app_state == 'virole_config':
            virole_configuration()
        
        elif st.session_state.app_state == 'virole_calculation':
            virole_calculation_interface()
        
        elif st.session_state.app_state == 'tube_config':
            tube_configuration()
        
        elif st.session_state.app_state == 'tube_calculation':
            tube_calculation_interface()

        elif st.session_state.app_state == 'plaque_calculation':
            plaque_calculation_interface()







        elif st.session_state.app_state == 'project_summary':
            project_summary()
        
        elif st.session_state.app_state == 'calculation_report':
            generate_calculation_report()
        
        else:
            st.error(f"État inconnu : {st.session_state.app_state}")
            st.write(f"Debug - État actuel: {st.session_state.get('app_state', 'undefined')}")
            
            col1, col2 = st.columns(2)
            with col1:
                if st.button("Retour accueil"):
                    st.session_state.app_state = 'intro'
                    st.rerun()
            with col2:
                if st.button("Redémarrer"):
                    st.session_state.clear()
                    safe_initialize_session()
                    st.rerun()
                
    except Exception as e:
        st.error(f"Erreur dans l'interface: {str(e)}")
        st.write(f"Debug - État: {st.session_state.get('app_state', 'undefined')}")
        st.write(f"Debug - Fond counter: {st.session_state.get('fond_counter', 'undefined')}")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            if st.button("Retour accueil"):
                st.session_state.app_state = 'intro'
                st.rerun()
        with col2:
            if st.button("Redémarrer"):
                st.session_state.clear()
                safe_initialize_session()
                st.rerun()
        with col3:
            if st.button("Reset complet"):
                for key in list(st.session_state.keys()):
                    del st.session_state[key]
                safe_initialize_session()
                st.rerun()

# ================================
# NAVIGATION SIDEBAR
# ================================

def show_navigation():
    """Affiche la navigation dans la sidebar"""
    st.sidebar.markdown("## Navigation")
    
    # Options de navigation
    nav_options = {
        "Accueil": "intro",
        "Résumé du projet": "project_summary",
        "Note de calcul": "calculation_report"
    }
    
    for label, state in nav_options.items():
        if st.sidebar.button(label, use_container_width=True):
            st.session_state.app_state = state
            st.rerun()
    
    # Informations sur le projet dans la sidebar
    st.sidebar.markdown("---")
    st.sidebar.markdown("### Informations Projet")
    
    # Champs éditables dans la sidebar
    project_name = st.sidebar.text_input(
        "Nom du projet", 
        value=st.session_state.get('project_name', 'Projet ASME'),
        key="sidebar_project_name"
    )
    
    client_name = st.sidebar.text_input(
        "Client", 
        value=st.session_state.get('client_name', ''),
        key="sidebar_client_name"
    )
    
    engineer = st.sidebar.text_input(
        "Ingénieur", 
        value=st.session_state.get('engineer', ''),
        key="sidebar_engineer"
    )
    
    project_date = st.sidebar.date_input(
        "Date", 
        value=st.session_state.get('project_date', datetime.now().date()),
        key="sidebar_project_date"
    )
    
    # Sauvegarder les informations automatiquement
    st.session_state.update({
        'project_name': project_name,
        'client_name': client_name,
        'engineer': engineer,
        'project_date': project_date
    })
    
    

def show_footer():
    """Affiche le pied de page"""
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666; padding: 1rem;">
        <p><strong>ASME Calculator</strong> v3.0.0 | Développé selon ASME Section VIII Division 1</p>
        <p>© 2025 - Tous droits réservés | Pour support technique: oulkadimaryem09@gmail.com</p>
        
    """, unsafe_allow_html=True)

# ================================
# POINT D'ENTRÉE DE L'APPLICATION
# ================================

if __name__ == "__main__":
    # Afficher la navigation dans la sidebar
    show_navigation()
    
    # Exécuter l'application principale
    main()
    
    # Afficher le pied de page
    show_footer()