/* Espace client, newsletter et consentement cookies — partagé par Kapicua et Encárgalo.
   Le site est donné par <body data-site="kapicua|encargalo">. Textes en fr / en / es,
   suivant <html lang>. Aucune donnée n'est envoyée ailleurs que sur /compte/api/. */
(function () {
  "use strict";
  var SITE = document.body.getAttribute("data-site");
  if (SITE !== "kapicua" && SITE !== "encargalo") return;
  var API = "/compte/api/";

  var I = {
    fr: {
      account: "Mon espace", close: "Fermer", login: "Connexion", register: "Créer mon espace",
      email: "E-mail", password: "Mot de passe", pwHint: "8 caractères minimum", name: "Nom et prénom", company: "Entreprise", phone: "Téléphone",
      nlOpt: "Je souhaite recevoir les nouveautés par e-mail (désinscription à tout moment).",
      terms: "J’accepte la <a href=\"/confidentialite/\" target=\"_blank\" rel=\"noopener\">politique de confidentialité</a>.",
      doLogin: "Se connecter", doRegister: "Créer mon espace", toRegister: "Pas encore d’espace ? Créer un compte", toLogin: "Déjà un espace ? Se connecter",
      forgot: "Mot de passe oublié ? Écrivez-nous, nous le réinitialisons.",
      loginLead: "Retrouvez vos demandes et leur avancement.", registerLead: "Votre espace pour suivre vos demandes, sans passer par la messagerie.",
      hello: "Bonjour", myRequests: "Mes demandes", none: "Aucune demande pour l’instant.", newReq: "Nouvelle demande",
      myInfo: "Mes informations", save: "Enregistrer", saved: "Enregistré.", prefs: "Préférences", nlToggle: "Recevoir les nouveautés par e-mail",
      logout: "Se déconnecter", del: "Supprimer mon espace", delConfirm: "Confirmer la suppression définitive", deleted: "Votre espace a été supprimé.",
      sent: "Demande envoyée. Pour aller plus vite, remplissez le dossier de votre site ci-dessous.", priceLbl: "Prix", noteLbl: "Message",
      pendingNote: "Créez votre espace ou connectez-vous : votre demande sera enregistrée juste après.",
      e: { invalid_email: "Adresse e-mail invalide.", weak_password: "Le mot de passe doit contenir au moins 8 caractères.", terms_required: "Merci d’accepter la politique de confidentialité.", email_taken: "Un espace existe déjà avec cet e-mail. Connectez-vous.", bad_credentials: "E-mail ou mot de passe incorrect.", too_many: "Trop de tentatives. Réessayez dans quelques minutes.", consent_required: "Merci de cocher la case de consentement.", login_required: "Merci de vous connecter.", invalid_request: "Merci de compléter les champs obligatoires.", phone: "Indiquez un numéro de téléphone valide.", generic: "Le service est momentanément indisponible. Réessayez plus tard." },
      nlTitle: "Newsletter", nlLead: "Nouveautés et conseils, une à deux fois par mois.", nlPh: "Votre e-mail", nlConsent: "J’accepte de recevoir la newsletter. <a href=\"/confidentialite/\">Confidentialité</a>", nlBtn: "S’inscrire", nlOk: "Merci, votre inscription est enregistrée.",
      ck: "Nous utilisons uniquement les cookies nécessaires (connexion à votre espace) et, avec votre accord, une préférence de langue enregistrée sur votre appareil. Aucun traceur publicitaire.",
      ckAccept: "Tout accepter", ckRefuse: "Refuser", ckCustom: "Personnaliser", ckSave: "Enregistrer mes choix", ckNeeded: "Nécessaires — connexion et sécurité (toujours actifs)", ckPrefs: "Préférences — mémoriser la langue choisie", ckMore: "En savoir plus",
      pTitle: "Demander mon site pilote", pLead: "Quelques choix pour préparer votre site pilote. Nous le retravaillerons ensemble ; si nous n’aboutissons pas, aucun paiement ne vous sera demandé.", sector: "Secteur d’activité", city: "Ville / île", website: "Site, Instagram ou Facebook actuel", message: "Ce que vous souhaitez (réservations, boutique, rendez-vous…)", pSend: "Envoyer ma demande", req: "obligatoire",
      kind: { pilote: "Site pilote", cotizacion: "Devis" },
      st: { "new": "Reçue", preparing: "En préparation", ready: "Site pilote prêt", won: "Validée", closed: "Clôturée", quoted: "Devis envoyé", paid: "Payée", ordered: "Achetée", shipped: "En route", delivered: "Livrée", cancelled: "Annulée" },
      dTitle: "Dossier de mon site", dNone: "Toutes les informations pour créer votre site : textes, horaires, offre, style, photos et logo. Comptez 10 minutes, en plusieurs fois si besoin.", dDraft: "Brouillon enregistré, pas encore envoyé.", dSent: "Envoyé le", dStart: "Remplir mon dossier", dOpen: "Ouvrir mon dossier", phoneWa: "WhatsApp",
      encNew: "Faire un devis", encSaved: "Devis enregistré dans votre espace. Nous le confirmons avant tout paiement."
    },
    en: {
      account: "My account", close: "Close", login: "Sign in", register: "Create my account",
      email: "Email", password: "Password", pwHint: "At least 8 characters", name: "Full name", company: "Company", phone: "Phone",
      nlOpt: "I would like to receive news by email (unsubscribe at any time).",
      terms: "I accept the <a href=\"/confidentialite/\" target=\"_blank\" rel=\"noopener\">privacy policy</a>.",
      doLogin: "Sign in", doRegister: "Create my account", toRegister: "No account yet? Create one", toLogin: "Already have an account? Sign in",
      forgot: "Forgot your password? Write to us and we will reset it.",
      loginLead: "Find your requests and their progress.", registerLead: "Your own space to follow your requests, no messaging app needed.",
      hello: "Hello", myRequests: "My requests", none: "No requests yet.", newReq: "New request",
      myInfo: "My details", save: "Save", saved: "Saved.", prefs: "Preferences", nlToggle: "Receive news by email",
      logout: "Sign out", del: "Delete my account", delConfirm: "Confirm permanent deletion", deleted: "Your account has been deleted.",
      sent: "Request sent. To speed things up, fill in your website file below.", priceLbl: "Price", noteLbl: "Message",
      pendingNote: "Create your account or sign in: your request will be saved right after.",
      e: { invalid_email: "Invalid email address.", weak_password: "The password must be at least 8 characters long.", terms_required: "Please accept the privacy policy.", email_taken: "An account already exists with this email. Please sign in.", bad_credentials: "Incorrect email or password.", too_many: "Too many attempts. Please try again in a few minutes.", consent_required: "Please tick the consent box.", login_required: "Please sign in.", invalid_request: "Please fill in the required fields.", phone: "Please enter a valid WhatsApp number.", generic: "The service is temporarily unavailable. Please try again later." },
      nlTitle: "Newsletter", nlLead: "News and tips, once or twice a month.", nlPh: "Your email", nlConsent: "I agree to receive the newsletter. <a href=\"/confidentialite/\">Privacy</a>", nlBtn: "Subscribe", nlOk: "Thank you, you are subscribed.",
      ck: "We only use necessary cookies (signing in to your account) and, with your consent, a language preference stored on your device. No advertising trackers.",
      ckAccept: "Accept all", ckRefuse: "Decline", ckCustom: "Customise", ckSave: "Save my choices", ckNeeded: "Necessary — sign-in and security (always on)", ckPrefs: "Preferences — remember the chosen language", ckMore: "Learn more",
      pTitle: "Request my pilot site", pLead: "A few choices to prepare your pilot site. We will refine it together; if we don’t get there, no payment will be asked of you.", sector: "Line of business", city: "Town / island", website: "Current website, Instagram or Facebook", message: "What you need (bookings, shop, appointments…)", pSend: "Send my request", req: "required",
      kind: { pilote: "Pilot site", cotizacion: "Quote" },
      st: { "new": "Received", preparing: "In preparation", ready: "Pilot site ready", won: "Confirmed", closed: "Closed", quoted: "Quote sent", paid: "Paid", ordered: "Purchased", shipped: "On its way", delivered: "Delivered", cancelled: "Cancelled" },
      dTitle: "My website file", dNone: "Everything we need to build your site: texts, hours, offer, style, photos and logo. Allow 10 minutes, in several sittings if needed.", dDraft: "Draft saved, not sent yet.", dSent: "Sent on", dStart: "Fill in my file", dOpen: "Open my file", phoneWa: "WhatsApp",
      encNew: "Get a quote", encSaved: "Quote saved in your account. We confirm it before any payment."
    },
    es: {
      account: "Mi cuenta", close: "Cerrar", login: "Iniciar sesión", register: "Crear mi cuenta",
      email: "Correo", password: "Contraseña", pwHint: "Mínimo 8 caracteres", name: "Nombre y apellido", company: "Empresa", phone: "Teléfono",
      nlOpt: "Quiero recibir novedades por correo (baja en cualquier momento).",
      terms: "Acepto la <a href=\"/confidentialite/\" target=\"_blank\" rel=\"noopener\">política de privacidad</a>.",
      doLogin: "Entrar", doRegister: "Crear mi cuenta", toRegister: "¿Aún no tienes cuenta? Crear una", toLogin: "¿Ya tienes cuenta? Entrar",
      forgot: "¿Olvidaste tu contraseña? Escríbenos y la restablecemos.",
      loginLead: "Encuentra tus pedidos y su avance.", registerLead: "Tu espacio para seguir tus pedidos, sin pasar por la mensajería.",
      hello: "Hola", myRequests: "Mis pedidos", none: "Todavía no hay pedidos.", newReq: "Nuevo pedido",
      myInfo: "Mis datos", save: "Guardar", saved: "Guardado.", prefs: "Preferencias", nlToggle: "Recibir novedades por correo",
      logout: "Cerrar sesión", del: "Eliminar mi cuenta", delConfirm: "Confirmar la eliminación definitiva", deleted: "Tu cuenta ha sido eliminada.",
      sent: "Solicitud enviada. Para ir más rápido, complete el expediente de su sitio aquí abajo.", priceLbl: "Precio", noteLbl: "Mensaje",
      pendingNote: "Crea tu cuenta o inicia sesión: tu pedido se guarda justo después.",
      e: { invalid_email: "Correo no válido.", weak_password: "La contraseña debe tener al menos 8 caracteres.", terms_required: "Acepta la política de privacidad.", email_taken: "Ya existe una cuenta con este correo. Inicia sesión.", bad_credentials: "Correo o contraseña incorrectos.", too_many: "Demasiados intentos. Vuelve a intentarlo en unos minutos.", consent_required: "Marca la casilla de consentimiento.", login_required: "Inicia sesión.", invalid_request: "Completa los campos obligatorios.", phone: "Escribe un número de WhatsApp válido.", generic: "El servicio no está disponible por el momento. Inténtalo más tarde." },
      nlTitle: "Boletín", nlLead: "Novedades y consejos, una o dos veces al mes.", nlPh: "Tu correo", nlConsent: "Acepto recibir el boletín. <a href=\"/confidentialite/\">Privacidad</a>", nlBtn: "Suscribirme", nlOk: "Gracias, tu suscripción está registrada.",
      ck: "Solo usamos las cookies necesarias (inicio de sesión en tu cuenta) y, con tu permiso, una preferencia de idioma guardada en tu dispositivo. Ningún rastreador publicitario.",
      ckAccept: "Aceptar todo", ckRefuse: "Rechazar", ckCustom: "Personalizar", ckSave: "Guardar mis opciones", ckNeeded: "Necesarias — inicio de sesión y seguridad (siempre activas)", ckPrefs: "Preferencias — recordar el idioma elegido", ckMore: "Más información",
      pTitle: "Solicitar mi sitio piloto", pLead: "Algunas opciones para preparar su sitio piloto. Lo trabajaremos juntos; si no llegamos a un resultado, no se le pedirá ningún pago.", sector: "Sector de actividad", city: "Ciudad / isla", website: "Sitio, Instagram o Facebook actual", message: "Lo que necesita (reservas, tienda, citas…)", pSend: "Enviar mi solicitud", req: "obligatorio",
      kind: { pilote: "Sitio piloto", cotizacion: "Cotización" },
      st: { "new": "Recibido", preparing: "En preparación", ready: "Sitio piloto listo", won: "Validado", closed: "Cerrado", quoted: "Cotizado", paid: "Pagado", ordered: "Comprado", shipped: "En camino", delivered: "Entregado", cancelled: "Cancelado" },
      dTitle: "Expediente de mi sitio", dNone: "Toda la información para crear su sitio: textos, horarios, oferta, estilo, fotos y logo. Unos 10 minutos, en varias veces si hace falta.", dDraft: "Borrador guardado, aún no enviado.", dSent: "Enviado el", dStart: "Completar mi expediente", dOpen: "Abrir mi expediente", phoneWa: "WhatsApp",
      encNew: "Hacer una cotización", encSaved: "Cotización guardada en tu cuenta. La confirmamos antes de cualquier pago."
    },
    pt: {
      account: "A minha conta", close: "Fechar", login: "Entrar", register: "Criar a minha conta",
      email: "E-mail", password: "Palavra-passe", pwHint: "mínimo 8 caracteres", name: "Nome e apelido", company: "Empresa", phone: "Telefone",
      nlOpt: "Quero receber as novidades por e-mail (cancelamento a qualquer momento).",
      terms: "Aceito a <a href=\"/confidentialite/\" target=\"_blank\" rel=\"noopener\">política de privacidade</a>.",
      doLogin: "Entrar", doRegister: "Criar a minha conta", toRegister: "Ainda não tem conta? Criar uma", toLogin: "Já tem conta? Entrar",
      forgot: "Esqueceu a palavra-passe? Escreva-nos e nós redefinimo-la.",
      loginLead: "Encontre os seus pedidos e o seu progresso.", registerLead: "A sua conta para acompanhar os seus pedidos, sem passar por mensagens.",
      hello: "Olá", myRequests: "Os meus pedidos", none: "Ainda não há pedidos.", newReq: "Novo pedido",
      myInfo: "Os meus dados", save: "Guardar", saved: "Guardado.", prefs: "Preferências", nlToggle: "Receber as novidades por e-mail",
      logout: "Sair", del: "Eliminar a minha conta", delConfirm: "Confirmar a eliminação definitiva", deleted: "A sua conta foi eliminada.",
      sent: "Pedido enviado. Para ir mais depressa, preencha o dossiê do seu site abaixo.", priceLbl: "Preço", noteLbl: "Mensagem",
      pendingNote: "Crie a sua conta ou entre: o seu pedido será registado logo a seguir.",
      e: { invalid_email: "Endereço de e-mail inválido.", weak_password: "A palavra-passe deve ter pelo menos 8 caracteres.", terms_required: "Aceite a política de privacidade.", email_taken: "Já existe uma conta com este e-mail. Entre.", bad_credentials: "E-mail ou palavra-passe incorretos.", too_many: "Demasiadas tentativas. Tente novamente dentro de alguns minutos.", consent_required: "Assinale a caixa de consentimento.", login_required: "Inicie sessão.", invalid_request: "Preencha os campos obrigatórios.", phone: "Indique um número de telefone válido.", generic: "O serviço está temporariamente indisponível. Tente mais tarde." },
      nlTitle: "Newsletter", nlLead: "Novidades e conselhos, uma a duas vezes por mês.", nlPh: "O seu e-mail", nlConsent: "Aceito receber a newsletter. <a href=\"/confidentialite/\">Privacidade</a>", nlBtn: "Subscrever", nlOk: "Obrigado, a sua subscrição está registada.",
      ck: "Usamos apenas os cookies necessários (ligação à sua conta) e, com o seu acordo, uma preferência de língua guardada no seu dispositivo. Nenhum rastreador publicitário.",
      ckAccept: "Aceitar tudo", ckRefuse: "Recusar", ckCustom: "Personalizar", ckSave: "Guardar as minhas escolhas", ckNeeded: "Necessários — ligação e segurança (sempre ativos)", ckPrefs: "Preferências — memorizar a língua escolhida", ckMore: "Saber mais",
      pTitle: "Pedir o meu site piloto", pLead: "Algumas escolhas para preparar o seu site piloto. Vamos trabalhá-lo juntos; se não chegarmos a um resultado, nenhum pagamento lhe será pedido.", sector: "Setor de atividade", city: "Cidade / ilha", website: "Site, Instagram ou Facebook atual", message: "O que deseja (reservas, loja, marcações…)", pSend: "Enviar o meu pedido", req: "obrigatório",
      kind: { pilote: "Site piloto", cotizacion: "Orçamento" },
      st: { "new": "Recebido", preparing: "Em preparação", ready: "Site piloto pronto", won: "Validado", closed: "Encerrado", quoted: "Orçamento enviado", paid: "Pago", ordered: "Comprado", shipped: "A caminho", delivered: "Entregue", cancelled: "Cancelado" },
      dTitle: "Dossiê do meu site", dNone: "Toda a informação para criar o seu site: textos, horários, oferta, estilo, fotos e logótipo. Conte 10 minutos, em várias vezes se for preciso.", dDraft: "Rascunho guardado, ainda não enviado.", dSent: "Enviado em", dStart: "Preencher o meu dossiê", dOpen: "Abrir o meu dossiê", phoneWa: "WhatsApp",
      encNew: "Fazer um orçamento", encSaved: "Orçamento guardado na sua conta. Confirmamo-lo antes de qualquer pagamento."
    },
    it: {
      account: "Il mio spazio", close: "Chiudi", login: "Accedi", register: "Crea il mio spazio",
      email: "E-mail", password: "Password", pwHint: "minimo 8 caratteri", name: "Nome e cognome", company: "Azienda", phone: "Telefono",
      nlOpt: "Desidero ricevere le novità via e-mail (disiscrizione in qualsiasi momento).",
      terms: "Accetto l'<a href=\"/confidentialite/\" target=\"_blank\" rel=\"noopener\">informativa sulla privacy</a>.",
      doLogin: "Accedi", doRegister: "Crea il mio spazio", toRegister: "Non ha ancora uno spazio? Crei un account", toLogin: "Ha già uno spazio? Acceda",
      forgot: "Password dimenticata? Ci scriva, la reimpostiamo noi.",
      loginLead: "Ritrovi le sue richieste e il loro avanzamento.", registerLead: "Il suo spazio per seguire le richieste, senza passare dai messaggi.",
      hello: "Buongiorno", myRequests: "Le mie richieste", none: "Nessuna richiesta per ora.", newReq: "Nuova richiesta",
      myInfo: "I miei dati", save: "Salva", saved: "Salvato.", prefs: "Preferenze", nlToggle: "Ricevere le novità via e-mail",
      logout: "Esci", del: "Elimina il mio spazio", delConfirm: "Conferma l'eliminazione definitiva", deleted: "Il suo spazio è stato eliminato.",
      sent: "Richiesta inviata. Per fare prima, compili qui sotto il dossier del suo sito.", priceLbl: "Prezzo", noteLbl: "Messaggio",
      pendingNote: "Crei il suo spazio o acceda: la sua richiesta sarà registrata subito dopo.",
      e: { invalid_email: "Indirizzo e-mail non valido.", weak_password: "La password deve contenere almeno 8 caratteri.", terms_required: "Accetti l'informativa sulla privacy.", email_taken: "Esiste già uno spazio con questa e-mail. Acceda.", bad_credentials: "E-mail o password errate.", too_many: "Troppi tentativi. Riprovi tra qualche minuto.", consent_required: "Spunti la casella del consenso.", login_required: "Effettui l'accesso.", invalid_request: "Compili i campi obbligatori.", phone: "Indichi un numero di telefono valido.", generic: "Il servizio è momentaneamente non disponibile. Riprovi più tardi." },
      nlTitle: "Newsletter", nlLead: "Novità e consigli, una o due volte al mese.", nlPh: "La sua e-mail", nlConsent: "Accetto di ricevere la newsletter. <a href=\"/confidentialite/\">Privacy</a>", nlBtn: "Iscriviti", nlOk: "Grazie, la sua iscrizione è registrata.",
      ck: "Usiamo solo i cookie necessari (accesso al suo spazio) e, con il suo consenso, una preferenza di lingua salvata sul suo dispositivo. Nessun tracciamento pubblicitario.",
      ckAccept: "Accetta tutto", ckRefuse: "Rifiuta", ckCustom: "Personalizza", ckSave: "Salva le mie scelte", ckNeeded: "Necessari — accesso e sicurezza (sempre attivi)", ckPrefs: "Preferenze — memorizzare la lingua scelta", ckMore: "Per saperne di più",
      pTitle: "Richiedere il mio sito pilota", pLead: "Alcune scelte per preparare il suo sito pilota. Lo rielaboreremo insieme; se non arriviamo a un risultato, non le sarà chiesto alcun pagamento.", sector: "Settore di attività", city: "Città / isola", website: "Sito, Instagram o Facebook attuale", message: "Cosa desidera (prenotazioni, negozio, appuntamenti…)", pSend: "Invia la mia richiesta", req: "obbligatorio",
      kind: { pilote: "Sito pilota", cotizacion: "Preventivo" },
      st: { "new": "Ricevuta", preparing: "In preparazione", ready: "Sito pilota pronto", won: "Convalidata", closed: "Chiusa", quoted: "Preventivo inviato", paid: "Pagata", ordered: "Acquistata", shipped: "In viaggio", delivered: "Consegnata", cancelled: "Annullata" },
      dTitle: "Dossier del mio sito", dNone: "Tutte le informazioni per creare il suo sito: testi, orari, offerta, stile, foto e logo. Calcoli 10 minuti, anche in più volte.", dDraft: "Bozza salvata, non ancora inviata.", dSent: "Inviato il", dStart: "Compilare il mio dossier", dOpen: "Aprire il mio dossier", phoneWa: "WhatsApp",
      encNew: "Fare un preventivo", encSaved: "Preventivo salvato nel suo spazio. Lo confermiamo prima di qualsiasi pagamento."
    },
    de: {
      account: "Mein Konto", close: "Schließen", login: "Anmelden", register: "Konto erstellen",
      email: "E-Mail", password: "Passwort", pwHint: "mindestens 8 Zeichen", name: "Vor- und Nachname", company: "Unternehmen", phone: "Telefon",
      nlOpt: "Ich möchte Neuigkeiten per E-Mail erhalten (jederzeit abbestellbar).",
      terms: "Ich akzeptiere die <a href=\"/confidentialite/\" target=\"_blank\" rel=\"noopener\">Datenschutzerklärung</a>.",
      doLogin: "Anmelden", doRegister: "Konto erstellen", toRegister: "Noch kein Konto? Jetzt erstellen", toLogin: "Schon ein Konto? Anmelden",
      forgot: "Passwort vergessen? Schreiben Sie uns, wir setzen es zurück.",
      loginLead: "Finden Sie Ihre Anfragen und deren Fortschritt.", registerLead: "Ihr Konto, um Ihre Anfragen zu verfolgen, ohne Nachrichtenchaos.",
      hello: "Guten Tag", myRequests: "Meine Anfragen", none: "Noch keine Anfrage.", newReq: "Neue Anfrage",
      myInfo: "Meine Angaben", save: "Speichern", saved: "Gespeichert.", prefs: "Einstellungen", nlToggle: "Neuigkeiten per E-Mail erhalten",
      logout: "Abmelden", del: "Konto löschen", delConfirm: "Endgültige Löschung bestätigen", deleted: "Ihr Konto wurde gelöscht.",
      sent: "Anfrage gesendet. Um schneller voranzukommen, füllen Sie unten das Dossier Ihrer Website aus.", priceLbl: "Preis", noteLbl: "Nachricht",
      pendingNote: "Erstellen Sie Ihr Konto oder melden Sie sich an: Ihre Anfrage wird direkt danach gespeichert.",
      e: { invalid_email: "Ungültige E-Mail-Adresse.", weak_password: "Das Passwort muss mindestens 8 Zeichen haben.", terms_required: "Bitte akzeptieren Sie die Datenschutzerklärung.", email_taken: "Mit dieser E-Mail gibt es bereits ein Konto. Bitte melden Sie sich an.", bad_credentials: "E-Mail oder Passwort falsch.", too_many: "Zu viele Versuche. Bitte in einigen Minuten erneut versuchen.", consent_required: "Bitte setzen Sie das Häkchen zur Einwilligung.", login_required: "Bitte melden Sie sich an.", invalid_request: "Bitte füllen Sie die Pflichtfelder aus.", phone: "Bitte geben Sie eine gültige Telefonnummer an.", generic: "Der Dienst ist vorübergehend nicht verfügbar. Bitte später erneut versuchen." },
      nlTitle: "Newsletter", nlLead: "Neuigkeiten und Tipps, ein- bis zweimal im Monat.", nlPh: "Ihre E-Mail", nlConsent: "Ich möchte den Newsletter erhalten. <a href=\"/confidentialite/\">Datenschutz</a>", nlBtn: "Abonnieren", nlOk: "Danke, Ihre Anmeldung ist gespeichert.",
      ck: "Wir verwenden nur notwendige Cookies (Anmeldung in Ihrem Konto) und, mit Ihrer Zustimmung, eine auf Ihrem Gerät gespeicherte Spracheinstellung. Keine Werbe-Tracker.",
      ckAccept: "Alle akzeptieren", ckRefuse: "Ablehnen", ckCustom: "Anpassen", ckSave: "Auswahl speichern", ckNeeded: "Notwendig — Anmeldung und Sicherheit (immer aktiv)", ckPrefs: "Einstellungen — gewählte Sprache merken", ckMore: "Mehr erfahren",
      pTitle: "Meine Pilot-Website anfragen", pLead: "Ein paar Angaben, um Ihre Pilot-Website vorzubereiten. Wir überarbeiten sie gemeinsam; kommen wir zu keinem Ergebnis, wird keine Zahlung verlangt.", sector: "Branche", city: "Stadt / Insel", website: "Aktuelle Website, Instagram oder Facebook", message: "Was Sie brauchen (Buchungen, Shop, Termine …)", pSend: "Anfrage senden", req: "Pflichtfeld",
      kind: { pilote: "Pilot-Website", cotizacion: "Angebot" },
      st: { "new": "Eingegangen", preparing: "In Vorbereitung", ready: "Pilot-Website bereit", won: "Bestätigt", closed: "Abgeschlossen", quoted: "Angebot gesendet", paid: "Bezahlt", ordered: "Gekauft", shipped: "Unterwegs", delivered: "Geliefert", cancelled: "Storniert" },
      dTitle: "Dossier meiner Website", dNone: "Alle Angaben, um Ihre Website zu erstellen: Texte, Öffnungszeiten, Angebot, Stil, Fotos und Logo. Etwa 10 Minuten, gern in mehreren Schritten.", dDraft: "Entwurf gespeichert, noch nicht gesendet.", dSent: "Gesendet am", dStart: "Mein Dossier ausfüllen", dOpen: "Mein Dossier öffnen", phoneWa: "WhatsApp",
      encNew: "Angebot erstellen", encSaved: "Angebot in Ihrem Konto gespeichert. Wir bestätigen es vor jeder Zahlung."
    }
  };
  function lang() { var l = document.documentElement.lang; return I[l] ? l : (SITE === "encargalo" ? "es" : "fr"); }
  function t() { return I[lang()]; }
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function errText(code) { var e = t().e; return e[code] || e.generic; }

  function api(path, method, data) {
    var o = { method: method || "GET", credentials: "same-origin", headers: {} };
    if (data !== undefined) { o.headers["content-type"] = "application/json"; o.body = JSON.stringify(data); }
    return fetch(API + path, o).then(function (r) {
      return r.json().catch(function () { return { ok: false, error: "generic" }; });
    }).catch(function () { return { ok: false, error: "generic" }; });
  }

  /* ---------------- Consentement ---------------- */
  var CK = "ks-consent";
  function consent() { try { return JSON.parse(localStorage.getItem(CK) || "null"); } catch (e) { return null; } }
  function setConsent(prefs) {
    try {
      localStorage.setItem(CK, JSON.stringify({ v: 1, prefs: !!prefs, at: new Date().toISOString() }));
      if (!prefs) { localStorage.removeItem("kap-lang"); localStorage.removeItem("enc-lang"); }
      else localStorage.setItem(SITE === "kapicua" ? "kap-lang" : "enc-lang", lang());
    } catch (e) {}
    hideCookie();
  }
  var ckEl = null, ckCustom = false;
  function renderCookie() {
    if (!ckEl) return;
    var x = t(), c = consent();
    ckEl.innerHTML = '<p>' + esc(x.ck) + ' <a href="/confidentialite/#cookies">' + esc(x.ckMore) + '</a></p>' +
      (ckCustom ? '<div class="ks-ck-opts"><label><input type="checkbox" checked disabled> ' + esc(x.ckNeeded) + '</label><label><input type="checkbox" id="ks-ck-prefs"' + (c && c.prefs ? " checked" : "") + '> ' + esc(x.ckPrefs) + '</label></div>' : "") +
      '<div class="ks-ck-btns">' + (ckCustom ? '<button type="button" class="ks-b" data-ck="save">' + esc(x.ckSave) + '</button>' :
        '<button type="button" class="ks-b" data-ck="all">' + esc(x.ckAccept) + '</button><button type="button" class="ks-b o" data-ck="none">' + esc(x.ckRefuse) + '</button><button type="button" class="ks-link" data-ck="custom">' + esc(x.ckCustom) + '</button>') + '</div>';
  }
  function showCookie(custom) {
    ckCustom = !!custom;
    if (!ckEl) {
      ckEl = document.createElement("div"); ckEl.className = "ks-cookie"; ckEl.setAttribute("role", "region"); ckEl.setAttribute("aria-label", "Cookies");
      ckEl.addEventListener("click", function (ev) {
        var b = ev.target.closest("[data-ck]"); if (!b) return;
        var a = b.getAttribute("data-ck");
        if (a === "all") setConsent(true);
        else if (a === "none") setConsent(false);
        else if (a === "custom") { ckCustom = true; renderCookie(); }
        else if (a === "save") setConsent(document.getElementById("ks-ck-prefs").checked);
      });
      document.body.appendChild(ckEl);
    }
    renderCookie();
    requestAnimationFrame(function () { ckEl.classList.add("on"); });
  }
  function hideCookie() { if (ckEl) { ckEl.classList.remove("on"); var el = ckEl; ckEl = null; setTimeout(function () { el.remove(); }, 500); } }

  /* ---------------- Panneau compte ---------------- */
  var panel, body, opener = null, state = { user: null, requests: [], view: "login", msg: "", err: "", pending: null, armed: false };
  function build() {
    panel = document.createElement("div");
    panel.className = "ks-panel"; panel.hidden = true;
    panel.innerHTML = '<div class="ks-scrim" data-ks-close></div><aside class="ks-box" role="dialog" aria-modal="true" aria-labelledby="ks-h"><div class="ks-top"><span class="ks-brand"></span><button type="button" class="ks-x" data-ks-close><span></span></button></div><div class="ks-body"></div></aside>';
    document.body.appendChild(panel);
    body = panel.querySelector(".ks-body");
    panel.addEventListener("click", function (ev) { if (ev.target.closest("[data-ks-close]")) close(); });
    panel.addEventListener("keydown", function (ev) {
      if (ev.key === "Escape") { ev.stopPropagation(); close(); }
      if (ev.key === "Tab") {
        var f = panel.querySelectorAll("a[href],button:not([disabled]),input:not([disabled]),textarea,select");
        if (!f.length) return;
        var a = f[0], z = f[f.length - 1];
        if (ev.shiftKey && document.activeElement === a) { ev.preventDefault(); z.focus(); }
        else if (!ev.shiftKey && document.activeElement === z) { ev.preventDefault(); a.focus(); }
      }
    });
    body.addEventListener("submit", onSubmit);
    body.addEventListener("click", onClick);
    body.addEventListener("change", onChange);
  }
  function open(view) {
    opener = document.activeElement;
    panel.hidden = false;
    document.documentElement.classList.add("ks-lock");
    requestAnimationFrame(function () { panel.classList.add("on"); });
    state.msg = ""; state.err = "";
    load().then(function () {
      if (state.user) state.view = view === "pilote" ? "pilote" : "home";
      else { state.wantPilote = view === "pilote"; state.view = view === "pilote" || view === "register" || state.pending ? "register" : "login"; }
      render(true);
    });
  }
  function close() {
    panel.classList.remove("on");
    document.documentElement.classList.remove("ks-lock");
    setTimeout(function () { panel.hidden = true; }, 450);
    state.armed = false;
    if (opener && opener.focus) opener.focus();
  }
  function load() {
    return api("me?site=" + SITE).then(function (r) {
      state.user = r && r.ok ? r.user : null;
      state.requests = r && r.ok && r.requests ? r.requests : [];
      state.brief = r && r.ok ? r.brief || null : null;
      state.dossier = r && r.ok ? r.dossier || null : null;
      syncHeader();
      try { document.dispatchEvent(new CustomEvent("ks:user", { detail: state.user })); } catch (e) {}
    });
  }
  function syncHeader() {
    document.querySelectorAll("[data-ks-open]").forEach(function (b) { b.classList.toggle("ks-in", !!state.user); });
  }
  function fdate(s) {
    try { return new Date(s).toLocaleDateString({ fr: "fr-FR", en: "en-GB", es: "es-DO", pt: "pt-PT", it: "it-IT", de: "de-DE" }[lang()], { day: "numeric", month: "short", year: "numeric" }); } catch (e) { return ""; }
  }
  function rd(n) { return "RD$" + Math.round(n || 0).toLocaleString("en-US"); }
  function field(id, label, type, val, req, extra) {
    return '<label class="ks-f"><span>' + esc(label) + (req ? ' <em>' + esc(t().req) + '</em>' : "") + '</span><input id="' + id + '" name="' + id + '" type="' + (type || "text") + '" value="' + esc(val || "") + '"' + (req ? " required" : "") + (extra || "") + '></label>';
  }
  function notes() {
    return (state.err ? '<p class="ks-err" role="alert">' + esc(state.err) + '</p>' : "") + (state.msg ? '<p class="ks-ok" role="status">' + esc(state.msg) + '</p>' : "");
  }
  function summary(r) {
    var x = t(), d = r.data || {};
    if (r.kind === "pilote") return '<b>' + esc(d.company) + '</b>' + (d.sector || d.city ? '<span>' + esc([pfTr("sector", d.sector), [d.city, pfTr("country", d.country)].filter(Boolean).join(", ")].filter(Boolean).join(" · ")) + '</span>' : "");
    var host = ""; try { host = d.link ? new URL(d.link).hostname.replace(/^www\./, "") : ""; } catch (e) {}
    return '<b>' + esc(rd(d.total)) + '</b><span>' + esc([host, d.qty ? "× " + d.qty : "", d.lb ? d.lb + " lb" : ""].filter(Boolean).join(" · ")) + '</span>';
  }
  /* ---------------- Formulaire « site pilote » : choix guidés, rien de vide ---------------- */
  var PL = {
    fr: { sector: "Secteur d’activité", country: "Pays", city: "Ville", presence: "Votre présence en ligne aujourd’hui", link: "Lien ou nom de la page", needs: "Ce dont vous avez besoin", langs: "Langues de votre site", other: "Précisez", msg: "Précisions", opt: "facultatif", multi: "plusieurs choix possibles",
      e: { company: "Indiquez le vrai nom de votre entreprise.", sector: "Choisissez votre secteur d’activité.", sectorO: "Précisez votre secteur d’activité.", country: "Choisissez votre pays.", countryO: "Précisez votre pays.", city: "Indiquez votre ville.", presence: "Indiquez votre présence en ligne (ou « Aucune »).", link: "Indiquez le lien ou le nom de votre page.", needs: "Choisissez au moins un besoin.", needsO: "Précisez votre besoin.", langs: "Choisissez au moins une langue.", langsO: "Précisez la langue." } },
    en: { sector: "Line of business", country: "Country", city: "Town / city", presence: "Your online presence today", link: "Link or page name", needs: "What you need", langs: "Languages of your site", other: "Please specify", msg: "Details", opt: "optional", multi: "several choices possible",
      e: { company: "Please enter your business's real name.", sector: "Please choose your line of business.", sectorO: "Please specify your line of business.", country: "Please choose your country.", countryO: "Please specify your country.", city: "Please enter your town or city.", presence: "Please tell us your online presence (or “None”).", link: "Please enter the link or name of your page.", needs: "Please choose at least one need.", needsO: "Please specify your need.", langs: "Please choose at least one language.", langsO: "Please specify the language." } },
    es: { sector: "Sector de actividad", country: "País", city: "Ciudad", presence: "Su presencia en línea hoy", link: "Enlace o nombre de la página", needs: "Lo que necesita", langs: "Idiomas de su sitio", other: "Precise", msg: "Detalles", opt: "opcional", multi: "varias opciones posibles",
      e: { company: "Indique el nombre real de su empresa.", sector: "Elija su sector de actividad.", sectorO: "Precise su sector de actividad.", country: "Elija su país.", countryO: "Precise su país.", city: "Indique su ciudad.", presence: "Indique su presencia en línea (o «Ninguna»).", link: "Indique el enlace o el nombre de su página.", needs: "Elija al menos una necesidad.", needsO: "Precise su necesidad.", langs: "Elija al menos un idioma.", langsO: "Precise el idioma." } },
    pt: { sector: "Setor de atividade", country: "País", city: "Cidade", presence: "A sua presença online hoje", link: "Link ou nome da página", needs: "Do que precisa", langs: "Línguas do seu site", other: "Especifique", msg: "Detalhes", opt: "opcional", multi: "várias escolhas possíveis",
      e: { company: "Indique o nome real da sua empresa.", sector: "Escolha o seu setor de atividade.", sectorO: "Especifique o seu setor de atividade.", country: "Escolha o seu país.", countryO: "Especifique o seu país.", city: "Indique a sua cidade.", presence: "Indique a sua presença online (ou «Nenhuma»).", link: "Indique o link ou o nome da sua página.", needs: "Escolha pelo menos uma necessidade.", needsO: "Especifique a sua necessidade.", langs: "Escolha pelo menos uma língua.", langsO: "Especifique a língua." } },
    it: { sector: "Settore di attività", country: "Paese", city: "Città", presence: "La sua presenza online oggi", link: "Link o nome della pagina", needs: "Di cosa ha bisogno", langs: "Lingue del suo sito", other: "Specifichi", msg: "Dettagli", opt: "facoltativo", multi: "più scelte possibili",
      e: { company: "Indichi il vero nome della sua azienda.", sector: "Scelga il suo settore di attività.", sectorO: "Specifichi il suo settore di attività.", country: "Scelga il suo paese.", countryO: "Specifichi il suo paese.", city: "Indichi la sua città.", presence: "Indichi la sua presenza online (o «Nessuna»).", link: "Indichi il link o il nome della sua pagina.", needs: "Scelga almeno un’esigenza.", needsO: "Specifichi la sua esigenza.", langs: "Scelga almeno una lingua.", langsO: "Specifichi la lingua." } },
    de: { sector: "Branche", country: "Land", city: "Stadt", presence: "Ihre Online-Präsenz heute", link: "Link oder Name der Seite", needs: "Was Sie brauchen", langs: "Sprachen Ihrer Website", other: "Bitte angeben", msg: "Details", opt: "optional", multi: "Mehrfachauswahl möglich",
      e: { company: "Bitte geben Sie den echten Namen Ihres Unternehmens an.", sector: "Bitte wählen Sie Ihre Branche.", sectorO: "Bitte geben Sie Ihre Branche an.", country: "Bitte wählen Sie Ihr Land.", countryO: "Bitte geben Sie Ihr Land an.", city: "Bitte geben Sie Ihre Stadt an.", presence: "Bitte geben Sie Ihre Online-Präsenz an (oder „Keine“).", link: "Bitte geben Sie den Link oder Namen Ihrer Seite an.", needs: "Bitte wählen Sie mindestens einen Bedarf.", needsO: "Bitte geben Sie Ihren Bedarf an.", langs: "Bitte wählen Sie mindestens eine Sprache.", langsO: "Bitte geben Sie die Sprache an." } }
  };
  var O = function (k, fr, en, es, pt, it, de) { return { k: k, fr: fr, en: en, es: es, pt: pt || en, it: it || en, de: de || en }; };
  var PG = {
    sector: { multi: false, o: [O("resto", "Restaurant, bar", "Restaurant, bar", "Restaurante, bar", "Restaurante, bar", "Ristorante, bar", "Restaurant, Bar"), O("salon", "Salon, beauté, bien-être", "Salon, beauty, wellness", "Salón, belleza, bienestar", "Salão, beleza, bem-estar", "Salone, bellezza, benessere", "Salon, Beauty, Wellness"), O("shop", "Boutique, commerce", "Shop, retail", "Tienda, comercio", "Loja, comércio", "Negozio, commercio", "Geschäft, Einzelhandel"), O("trade", "Artisan, BTP", "Trades, building", "Oficios, construcción", "Artesão, construção", "Artigiano, edilizia", "Handwerk, Bau"), O("rental", "Location (villa, voiture, bateau)", "Rental (villa, car, boat)", "Alquiler (villa, coche, barco)", "Aluguer (villa, carro, barco)", "Noleggio (villa, auto, barca)", "Vermietung (Villa, Auto, Boot)"), O("hotel", "Hôtel, hébergement", "Hotel, accommodation", "Hotel, alojamiento", "Hotel, alojamento", "Hotel, alloggio", "Hotel, Unterkunft"), O("services", "Services aux particuliers", "Personal services", "Servicios a particulares", "Serviços a particulares", "Servizi alla persona", "Dienstleistungen für Privatkunden"), O("pro", "Profession libérale, conseil", "Professional, consulting", "Profesional, consultoría", "Profissão liberal, consultoria", "Libera professione, consulenza", "Freiberuf, Beratung"), O("other", "Autre", "Other", "Otro", "Outro", "Altro", "Andere")] },
    country: { multi: false, o: [O("sbh", "Saint-Barthélemy", "St Barthélemy", "San Bartolomé", "São Bartolomeu", "Saint-Barthélemy", "Saint-Barthélemy"), O("sxm", "Saint-Martin", "Saint Martin", "San Martín", "São Martinho", "Saint-Martin", "Saint-Martin"), O("gp", "Guadeloupe", "Guadeloupe", "Guadalupe", "Guadalupe", "Guadalupa", "Guadeloupe"), O("mq", "Martinique", "Martinique", "Martinica", "Martinica", "Martinica", "Martinique"), O("do", "République dominicaine", "Dominican Republic", "República Dominicana", "República Dominicana", "Repubblica Dominicana", "Dominikanische Republik"), O("fr", "France", "France", "Francia", "França", "Francia", "Frankreich"), O("us", "États-Unis", "United States", "Estados Unidos", "Estados Unidos", "Stati Uniti", "Vereinigte Staaten"), O("other", "Autre pays", "Other country", "Otro país", "Outro país", "Altro paese", "Anderes Land")] },
    presence: { multi: true, none: "none", o: [O("none", "Aucune", "None", "Ninguna", "Nenhuma", "Nessuna", "Keine"), O("ig", "Instagram", "Instagram", "Instagram", "Instagram", "Instagram", "Instagram"), O("fb", "Facebook", "Facebook", "Facebook", "Facebook", "Facebook", "Facebook"), O("google", "Fiche Google", "Google listing", "Ficha de Google", "Ficha do Google", "Scheda Google", "Google-Eintrag"), O("site", "Site internet", "Website", "Sitio web", "Site", "Sito web", "Website"), O("tiktok", "TikTok", "TikTok", "TikTok", "TikTok", "TikTok", "TikTok")] },
    needs: { multi: true, o: [O("booking", "Réservations", "Bookings", "Reservas", "Reservas", "Prenotazioni", "Buchungen"), O("appt", "Rendez-vous", "Appointments", "Citas", "Marcações", "Appuntamenti", "Termine"), O("cc", "Click & collect", "Click & collect", "Click & collect", "Click & collect", "Click & collect", "Click & collect"), O("shop", "Boutique en ligne", "Online shop", "Tienda en línea", "Loja online", "Negozio online", "Onlineshop"), O("quote", "Demandes de devis", "Quote requests", "Solicitudes de presupuesto", "Pedidos de orçamento", "Richieste di preventivo", "Angebotsanfragen"), O("menu", "Carte ou catalogue", "Menu or catalogue", "Carta o catálogo", "Menu ou catálogo", "Menù o catalogo", "Speisekarte oder Katalog"), O("cash", "Caisse et dépenses", "Till and expenses", "Caja y gastos", "Caixa e despesas", "Cassa e spese", "Kasse und Ausgaben"), O("stock", "Stock", "Stock", "Inventario", "Stock", "Magazzino", "Lager"), O("clients", "Fichier clients", "Customer file", "Fichero de clientes", "Ficheiro de clientes", "Archivio clienti", "Kundenkartei"), O("other", "Autre", "Other", "Otro", "Outro", "Altro", "Andere")] },
    langs: { multi: true, o: [O("fr", "Français", "French", "Francés", "Francês", "Francese", "Französisch"), O("en", "Anglais", "English", "Inglés", "Inglês", "Inglese", "Englisch"), O("es", "Espagnol", "Spanish", "Español", "Espanhol", "Spagnolo", "Spanisch"), O("pt", "Portugais", "Portuguese", "Portugués", "Português", "Portoghese", "Portugiesisch"), O("it", "Italien", "Italian", "Italiano", "Italiano", "Italiano", "Italienisch"), O("de", "Allemand", "German", "Alemán", "Alemão", "Tedesco", "Deutsch"), O("other", "Autre", "Other", "Otro", "Outra", "Altra", "Andere")] }
  };
  var pf = null;
  function pfReset() { pf = { company: (state.user && state.user.company) || "", city: "", link: "", msg: "", o: {}, sel: { sector: [], country: [], presence: [], needs: [], langs: [lang()] }, bad: "" }; }
  function meaningful(s) {
    s = String(s || "").trim();
    if (/^[A-Z0-9&.' -]{2,8}$/.test(s) && /[A-Z]{2}/.test(s)) return true;
    var letters = s.replace(/[^A-Za-zÀ-ÖØ-öø-ÿ]/g, "").toLowerCase();
    if (letters.length < 2) return false;
    if (/^(.)\1+$/.test(letters)) return false;
    if (!/[aeiouyàâäéèêëîïôöùûüÿáíóú]/.test(letters)) return false;
    if (letters.length >= 4 && /^(.{1,3})\1+.{0,2}$/.test(letters)) return false;
    if (letters.length >= 5 && new Set(letters.split("")).size <= 2) return false;
    return !/^(test|essai|prueba|asdf|qwerty|azerty|na|nd|none|aucun|aucune|rien|nada|ninguno|ninguna|xx+|abc)$/i.test(letters);
  }
  function chipGroup(g, x, req) {
    var L = PL[lang()], def = PG[g], sel = pf.sel[g], bad = pf.bad === g || pf.bad === g + "O";
    var h = '<fieldset class="ks-g' + (bad ? " ks-bad" : "") + '" data-g="' + g + '"><legend>' + esc(L[g]) + (req ? ' <em>' + esc(x.req) + '</em>' : "") + (def.multi ? ' <i>' + esc(L.multi) + '</i>' : "") + '</legend><div class="ks-chips">';
    def.o.forEach(function (o) { h += '<button type="button" class="ks-chip" data-chip="' + g + '" data-v="' + o.k + '" aria-pressed="' + (sel.indexOf(o.k) > -1) + '">' + esc(o[lang()]) + '</button>'; });
    h += '</div>';
    if (def.o.some(function (o) { return o.k === "other"; })) h += '<input class="ks-other" id="ks-o-' + g + '" type="text" maxlength="80" placeholder="' + esc(L.other) + '" value="' + esc(pf.o[g] || "") + '"' + (sel.indexOf("other") > -1 ? "" : " hidden") + '>';
    return h + '</fieldset>';
  }
  function pfForm(x) {
    if (!pf) pfReset();
    var L = PL[lang()], showLink = pf.sel.presence.some(function (k) { return k !== "none"; });
    var f = function (id, key, label, req, v, extra, bad) { return '<label class="ks-f' + (bad ? " ks-bad" : "") + '"><span>' + esc(label) + (req ? ' <em>' + esc(x.req) + '</em>' : ' <em>' + esc(L.opt) + '</em>') + '</span><input id="' + id + '" type="text" value="' + esc(v) + '"' + (extra || "") + '></label>'; };
    return '<form class="ks-form" data-f="pilote" novalidate>' +
      f("ks-pc", "company", x.company, true, pf.company, ' maxlength="120" autocomplete="organization"', pf.bad === "company") +
      chipGroup("sector", x, true) + chipGroup("country", x, true) +
      f("ks-pv", "city", L.city, true, pf.city, ' maxlength="80" autocomplete="address-level2"', pf.bad === "city") +
      chipGroup("presence", x, true) +
      '<div class="ks-linkw"' + (showLink ? "" : " hidden") + '>' + f("ks-pw2", "link", L.link, true, pf.link, ' maxlength="300" placeholder="instagram.com/… · @…"', pf.bad === "link") + '</div>' +
      chipGroup("needs", x, true) + chipGroup("langs", x, true) +
      '<label class="ks-f"><span>' + esc(L.msg) + ' <em>' + esc(L.opt) + '</em></span><textarea id="ks-pm" rows="3" maxlength="1500">' + esc(pf.msg) + '</textarea></label>' +
      '<button class="ks-b ks-full" type="submit">' + esc(x.pSend) + '</button></form>';
  }
  function pfSave() {
    if (!pf) return;
    pf.company = val("ks-pc"); pf.city = val("ks-pv"); pf.link = val("ks-pw2"); pf.msg = val("ks-pm");
    ["sector", "country", "needs", "langs"].forEach(function (g) { var e = document.getElementById("ks-o-" + g); if (e) pf.o[g] = e.value.trim(); });
  }
  function pfChip(btn) {
    var g = btn.getAttribute("data-chip"), v = btn.getAttribute("data-v"), def = PG[g], sel = pf.sel[g];
    var on = sel.indexOf(v) > -1;
    if (!def.multi) pf.sel[g] = on ? [] : [v];
    else if (on) sel.splice(sel.indexOf(v), 1);
    else { if (def.none) { if (v === def.none) sel.length = 0; else if (sel.indexOf(def.none) > -1) sel.splice(sel.indexOf(def.none), 1); } sel.push(v); }
    var box = btn.closest(".ks-g");
    box.querySelectorAll(".ks-chip").forEach(function (b) { b.setAttribute("aria-pressed", pf.sel[g].indexOf(b.getAttribute("data-v")) > -1); });
    box.classList.remove("ks-bad");
    var oth = document.getElementById("ks-o-" + g);
    if (oth) { var show = pf.sel[g].indexOf("other") > -1; oth.hidden = !show; if (show && !on) oth.focus(); }
    if (g === "presence") { var w = panel.querySelector(".ks-linkw"); if (w) w.hidden = !pf.sel.presence.some(function (k) { return k !== "none"; }); }
  }
  function pfTr(g, s) {
    if (!s) return "";
    var opts = PG[g].o, l = lang();
    var one = function (t) { var o = opts.filter(function (z) { return z.fr === t; })[0]; return o ? o[l] : t; };
    var whole = one(s); if (whole !== s) return whole;
    return s.split(", ").map(one).join(", ");
  }
  function pfLabels(g) {
    return pf.sel[g].map(function (k) { if (k === "other") return pf.o[g] || ""; var o = PG[g].o.filter(function (z) { return z.k === k; })[0]; return o ? o.fr : ""; }).filter(Boolean);
  }
  function pfCheck() {
    var L = PL[lang()].e;
    var need = function (g) { return pf.sel[g].length > 0; };
    var oth = function (g) { return pf.sel[g].indexOf("other") < 0 || meaningful(pf.o[g]); };
    if (!meaningful(pf.company)) return ["company", L.company];
    if (!need("sector")) return ["sector", L.sector];
    if (!oth("sector")) return ["sectorO", L.sectorO];
    if (!need("country")) return ["country", L.country];
    if (!oth("country")) return ["countryO", L.countryO];
    if (!meaningful(pf.city)) return ["city", L.city];
    if (!need("presence")) return ["presence", L.presence];
    if (pf.sel.presence.some(function (k) { return k !== "none"; }) && !/[A-Za-z0-9]{3,}/.test(pf.link.replace(/https?:\/\/|www\.|instagram\.com|facebook\.com|tiktok\.com/gi, ""))) return ["link", L.link];
    if (!need("needs")) return ["needs", L.needs];
    if (!oth("needs")) return ["needsO", L.needsO];
    if (!need("langs")) return ["langs", L.langs];
    if (!oth("langs")) return ["langsO", L.langsO];
    return null;
  }

  function render(focus) {
    if (pf && panel && panel.querySelector('[data-f="pilote"]')) pfSave();
    var x = t(), v = state.view, h = "";
    panel.querySelector(".ks-brand").innerHTML = SITE === "kapicua" ? '<svg class="dom" viewBox="0 0 40 20" aria-hidden="true" focusable="false"><rect x=".8" y=".8" width="38.4" height="18.4" rx="3.6" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M20 4v12" stroke="currentColor" stroke-width="1.2"/><g fill="currentColor"><circle cx="7.5" cy="6.3" r="1.75"/><circle cx="13" cy="6.3" r="1.75"/><circle cx="7.5" cy="13.7" r="1.75"/><circle cx="13" cy="13.7" r="1.75"/><circle cx="30" cy="10" r="2.1"/></g></svg>Kapicua' : "Encárgalo";
    panel.querySelector(".ks-x").setAttribute("aria-label", x.close);
    if (v === "login" || v === "register") {
      var reg = v === "register";
      h = '<p class="ks-caps">' + esc(x.account) + '</p><h2 id="ks-h">' + esc(reg ? x.register : x.login) + '</h2><p class="ks-lead">' + esc(reg ? x.registerLead : x.loginLead) + '</p>' +
        (state.pending ? '<p class="ks-note">' + esc(x.pendingNote) + '</p>' : "") + notes() +
        '<form class="ks-form" data-f="' + v + '" novalidate>' +
        (reg ? field("ks-name", x.name, "text", "", false, ' autocomplete="name" maxlength="100"') + (SITE === "kapicua" ? field("ks-company", x.company, "text", "", false, ' autocomplete="organization" maxlength="120"') : "") : "") +
        field("ks-email", x.email, "email", "", true, ' autocomplete="email" maxlength="254"') +
        field("ks-pw", x.password + (reg ? " — " + x.pwHint : ""), "password", "", true, ' autocomplete="' + (reg ? "new-password" : "current-password") + '" minlength="' + (reg ? 8 : 1) + '" maxlength="200"') +
        (reg ? field("ks-phone", SITE === "encargalo" ? x.phoneWa : x.phone, "tel", "", SITE === "encargalo", ' autocomplete="tel" maxlength="40"') +
          '<label class="ks-c"><input type="checkbox" id="ks-nl"> <span>' + esc(x.nlOpt) + '</span></label><label class="ks-c"><input type="checkbox" id="ks-terms" required> <span>' + x.terms + '</span></label>' : "") +
        '<button class="ks-b ks-full" type="submit">' + esc(reg ? x.doRegister : x.doLogin) + '</button></form>' +
        '<button type="button" class="ks-link" data-go="' + (reg ? "login" : "register") + '">' + esc(reg ? x.toLogin : x.toRegister) + '</button>' +
        (reg ? "" : '<p class="ks-small">' + esc(x.forgot) + '</p>');
    } else if (v === "pilote") {
      h = '<p class="ks-caps">' + esc(x.account) + '</p><h2 id="ks-h">' + esc(x.pTitle) + '</h2><p class="ks-lead">' + esc(x.pLead) + '</p>' + notes() +
        pfForm(x) +
        '<button type="button" class="ks-link" data-go="home">← ' + esc(x.myRequests) + '</button>';
    } else {
      var u = state.user || {};
      h = '<p class="ks-caps">' + esc(x.account) + '</p><h2 id="ks-h">' + esc(x.hello) + (u.name ? ", " + esc(u.name.split(" ")[0]) : "") + '.</h2>' + notes() +
        '<section class="ks-sec"><div class="ks-row"><h3>' + esc(x.myRequests) + '</h3><button type="button" class="ks-b sm" data-go="' + (SITE === "kapicua" ? "pilote" : "cotiza") + '">' + esc(SITE === "kapicua" ? x.newReq : x.encNew) + '</button></div>' +
        (state.requests.length ? '<ul class="ks-reqs">' + state.requests.map(function (r) {
          return '<li><div class="ks-rq"><span class="ks-caps">' + esc((x.kind[r.kind] || r.kind) + " · " + fdate(r.created_at)) + '</span>' + summary(r) + '</div><span class="ks-st s-' + esc(r.status) + '">' + esc(x.st[r.status] || r.status) + '</span>' +
            (r.price || r.note ? '<p class="ks-adm">' + (r.price ? '<b>' + esc(x.priceLbl) + ' :</b> ' + esc(r.price) + (r.note ? "<br>" : "") : "") + (r.note ? esc(r.note) : "") + '</p>' : "") + '</li>';
        }).join("") + '</ul>' : '<p class="ks-small">' + esc(x.none) + '</p>') + '</section>' +
        (SITE === "kapicua" ? '<section class="ks-sec ks-dos"><h3>' + esc(x.dTitle) + '</h3><p class="ks-small" style="margin:0 0 16px">' + esc(state.brief && state.brief.submitted_at ? x.dSent + " " + fdate(state.brief.submitted_at) + (state.dossier ? " · " + (x.st[state.dossier.status] || "") : "") : state.brief ? x.dDraft : x.dNone) + '</p>' +
          (state.dossier && (state.dossier.price || state.dossier.note) ? '<p class="ks-adm" style="margin:0 0 16px">' + (state.dossier.price ? "<b>" + esc(x.priceLbl) + " :</b> " + esc(state.dossier.price) + (state.dossier.note ? "<br>" : "") : "") + esc(state.dossier.note || "") + "</p>" : "") +
          '<a class="ks-b ks-full" href="/offre/dossier/">' + esc(state.brief ? x.dOpen : x.dStart) + '</a></section>' : "") +
        '<section class="ks-sec"><h3>' + esc(x.myInfo) + '</h3><form class="ks-form" data-f="profile" novalidate>' + field("ks-name", x.name, "text", u.name, false, ' autocomplete="name" maxlength="100"') + (SITE === "kapicua" ? field("ks-company", x.company, "text", u.company, false, ' autocomplete="organization" maxlength="120"') : "") + field("ks-phone", x.phone, "tel", u.phone, false, ' autocomplete="tel" maxlength="40"') +
        '<p class="ks-small">' + esc(x.email) + ' : ' + esc(u.email) + '</p><button class="ks-b o" type="submit">' + esc(x.save) + '</button></form></section>' +
        '<section class="ks-sec"><h3>' + esc(x.prefs) + '</h3><label class="ks-c"><input type="checkbox" id="ks-nlt"' + (u.newsletter ? " checked" : "") + '> <span>' + esc(x.nlToggle) + '</span></label></section>' +
        '<section class="ks-sec ks-end"><button type="button" class="ks-link" data-act="logout">' + esc(x.logout) + '</button><button type="button" class="ks-link danger" data-act="delete">' + esc(state.armed ? x.delConfirm : x.del) + '</button></section>';
    }
    /* Conserver la saisie quand on réaffiche la même vue (message d'erreur, changement de langue). */
    var keep = {};
    if (body.getAttribute("data-v") === v) body.querySelectorAll("input[id],textarea[id]").forEach(function (el) { keep[el.id] = el.type === "checkbox" ? el.checked : el.value; });
    body.innerHTML = h;
    body.setAttribute("data-v", v);
    Object.keys(keep).forEach(function (id) { var el = document.getElementById(id); if (!el || id === "ks-nlt") return; if (el.type === "checkbox") el.checked = keep[id]; else el.value = keep[id]; });
    if (focus) { var f = v === "home" ? body.querySelector("h2") : body.querySelector("input:not([type=checkbox]),h2"); body.scrollTop = 0; if (f) { if (f.tagName === "H2") f.setAttribute("tabindex", "-1"); f.focus({ preventScroll: true }); } }
  }
  function val(id) { var e = document.getElementById(id); return e ? e.value.trim() : ""; }
  function busy(form, on) { var b = form.querySelector("button[type=submit]"); if (b) { b.disabled = on; b.classList.toggle("busy", on); } }
  function afterAuth() {
    return load().then(function () {
      if (state.pending) {
        var p = state.pending; state.pending = null;
        return api("request", "POST", { site: SITE, kind: p.kind, data: p.data }).then(function (r) {
          if (r.ok) { state.msg = SITE === "kapicua" ? t().sent : t().encSaved; return load(); }
          state.err = errText(r.error);
        });
      }
    }).then(function () {
      if (!state.wantPilote && !state.msg && document.body.getAttribute("data-ks-after") === "stay") { state.view = "home"; render(); return close(); }
      state.view = state.wantPilote ? "pilote" : "home"; state.wantPilote = false; render(true);
    });
  }
  function onSubmit(ev) {
    ev.preventDefault();
    var form = ev.target, f = form.getAttribute("data-f"), x = t();
    state.err = ""; state.msg = "";
    var done = function (r) { busy(form, false); if (!r.ok) { state.err = errText(r.error); render(); } return r; };
    busy(form, true);
    if (f === "login") {
      api("login", "POST", { site: SITE, email: val("ks-email"), password: document.getElementById("ks-pw").value }).then(done).then(function (r) { if (r.ok) afterAuth(); });
    } else if (f === "register") {
      if (!document.getElementById("ks-terms").checked) { busy(form, false); state.err = x.e.terms_required; return render(); }
      var pw = document.getElementById("ks-pw").value;
      if (SITE === "encargalo" && val("ks-phone").replace(/\D/g, "").length < 7) { busy(form, false); state.err = x.e.phone; return render(); }
      if (pw.length < 8) { busy(form, false); state.err = x.e.weak_password; return render(); }
      api("register", "POST", { site: SITE, email: val("ks-email"), password: pw, name: val("ks-name"), company: val("ks-company"), phone: val("ks-phone"), lang: lang(), newsletter: document.getElementById("ks-nl").checked, terms: true })
        .then(done).then(function (r) { if (r.ok) afterAuth(); });
    } else if (f === "pilote") {
      pfSave();
      var bad = pfCheck();
      if (bad) { busy(form, false); pf.bad = bad[0]; state.err = bad[1]; render(); var el = panel.querySelector(".ks-bad"); if (el) { el.scrollIntoView({ block: "center" }); var i = el.querySelector("input:not([hidden])"); if (i) i.focus(); } return; }
      pf.bad = "";
      var co = pfLabels("country");
      var d = { company: pf.company, sector: pfLabels("sector").join(", "), country: co.join(", "), city: pf.city, presence: pfLabels("presence"), website: pf.sel.presence.some(function (k) { return k !== "none"; }) ? pf.link : "", needs: pfLabels("needs"), langs: pfLabels("langs"), message: pf.msg };
      api("request", "POST", { site: SITE, kind: "pilote", data: d }).then(done).then(function (r) { if (r.ok) { pf = null; state.msg = x.sent; load().then(function () { state.view = "home"; render(true); }); } });
    } else if (f === "profile") {
      api("me?site=" + SITE, "PATCH", { name: val("ks-name"), company: SITE === "kapicua" ? val("ks-company") : undefined, phone: val("ks-phone"), lang: lang() }).then(done).then(function (r) { if (r.ok) { state.msg = x.saved; load().then(function () { render(); }); } });
    }
  }
  function onClick(ev) {
    var chip = ev.target.closest("[data-chip]");
    if (chip && pf) { pfChip(chip); return; }
    var go = ev.target.closest("[data-go]"), act = ev.target.closest("[data-act]");
    if (go && go.getAttribute("data-go") === "pilote") pf = null;
    if (go) {
      var v = go.getAttribute("data-go");
      state.err = ""; state.msg = ""; state.armed = false;
      if (v === "cotiza") { close(); var c = document.getElementById("cotiza"); if (c) c.scrollIntoView({ behavior: "smooth" }); return; }
      state.view = v; render(true);
    }
    if (act) {
      var a = act.getAttribute("data-act");
      if (a === "logout") api("logout", "POST", { site: SITE }).then(function () { state.user = null; state.requests = []; syncHeader(); state.view = "login"; state.msg = ""; render(true); });
      if (a === "delete") {
        if (!state.armed) { state.armed = true; return render(); }
        api("me?site=" + SITE, "DELETE").then(function (r) { state.armed = false; if (!r.ok) { state.err = errText(r.error); return render(); } state.user = null; state.requests = []; syncHeader(); state.view = "login"; state.msg = t().deleted; render(true); });
      }
    }
  }
  function onChange(ev) {
    if (ev.target.id === "ks-nlt") {
      var on = ev.target.checked;
      api("me?site=" + SITE, "PATCH", { newsletter: on }).then(function (r) { if (r.ok) { state.user.newsletter = on; state.msg = t().saved; state.err = ""; } else { state.err = errText(r.error); } render(); });
    }
  }

  /* ---------------- Newsletter (pied de page) ---------------- */
  function renderNewsletters() {
    document.querySelectorAll("[data-ks-newsletter]").forEach(function (box) {
      var x = t(), done = box.getAttribute("data-done") === "1";
      box.innerHTML = '<p class="ks-caps ks-nl-t">' + esc(x.nlTitle) + '</p><p class="ks-nl-l">' + esc(x.nlLead) + '</p>' +
        (done ? '<p class="ks-ok" role="status">' + esc(x.nlOk) + '</p>' :
          '<form class="ks-nl" novalidate><div class="ks-nl-row"><input type="email" name="email" required maxlength="254" autocomplete="email" placeholder="' + esc(x.nlPh) + '" aria-label="' + esc(x.nlPh) + '"><button type="submit">' + esc(x.nlBtn) + '</button></div><label class="ks-c"><input type="checkbox" name="consent"> <span>' + x.nlConsent + '</span></label><p class="ks-err" role="alert" hidden></p></form>');
    });
  }
  document.addEventListener("submit", function (ev) {
    var form = ev.target;
    if (!form.classList || !form.classList.contains("ks-nl")) return;
    ev.preventDefault();
    var box = form.closest("[data-ks-newsletter]"), errEl = form.querySelector(".ks-err"), x = t();
    var show = function (m) { errEl.textContent = m; errEl.hidden = false; };
    if (!form.consent.checked) return show(x.e.consent_required);
    var b = form.querySelector("button"); b.disabled = true;
    api("newsletter", "POST", { site: SITE, email: form.email.value.trim(), lang: lang(), consent: true }).then(function (r) {
      b.disabled = false;
      if (r.ok) { box.setAttribute("data-done", "1"); renderNewsletters(); } else show(errText(r.error));
    });
  });

  /* ---------------- API publique pour les pages ---------------- */
  window.KS = {
    open: function (v) { open(v); },
    save: function (kind, data) {
      return load().then(function () {
        if (!state.user) { state.pending = { kind: kind, data: data }; return open(); }
        return api("request", "POST", { site: SITE, kind: kind, data: data }).then(function (r) {
          state.msg = r.ok ? t().encSaved : ""; state.err = r.ok ? "" : errText(r.error);
          opener = document.activeElement; panel.hidden = false; document.documentElement.classList.add("ks-lock");
          requestAnimationFrame(function () { panel.classList.add("on"); });
          return load().then(function () { state.view = "home"; render(true); });
        });
      });
    },
    cookies: function () { showCookie(true); }
  };

  /* ---------------- Démarrage ---------------- */
  build();
  document.addEventListener("click", function (ev) {
    var o = ev.target.closest("[data-ks-open]");
    if (o) { ev.preventDefault(); if (o.closest(".overlay")) { var c = document.querySelector("[data-menu-close]"); if (c) c.click(); } open(o.getAttribute("data-ks-open")); }
    var c2 = ev.target.closest("[data-ks-cookies]");
    if (c2) { ev.preventDefault(); showCookie(true); }
  });
  renderNewsletters();
  if (!consent()) setTimeout(function () { showCookie(false); }, 900);
  new MutationObserver(function () { renderNewsletters(); renderCookie(); if (!panel.hidden) render(); }).observe(document.documentElement, { attributes: true, attributeFilter: ["lang"] });
  load();
})();
