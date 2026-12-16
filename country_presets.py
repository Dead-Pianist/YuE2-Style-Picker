"""Country-specific arrangement ideas; curated musical prompts, not a claim of exhaustive national styles."""
# name, flag, regional parent, alternative names, (preset name, musical description)
COUNTRIES = [
("USA","🇺🇸","North American","United States United States of America American US",[
("Country Nashville","modern Nashville country arrangement, acoustic guitar, pedal steel, fiddle, warm bass, steady country drums and a memorable lead melody"),
("Southern Blues","Southern American blues, expressive slide guitar, bluesy piano, walking bass, relaxed rhythmic drums"),
("Classic Soul","American classic soul arrangement, warm electric piano, Hammond organ, expressive brass, groove bass and live drums"),
("Detroit Motown","Motown-inspired soul arrangement, melodic bassline, tambourine, bright guitars, piano and punchy brass"),
("New York Jazz","small-group bebop-inspired jazz, expressive saxophone, piano voicings, upright bass and swinging drums"),
("West Coast Hip Hop","West Coast hip-hop instrumental, funky synth lead, deep bass, crisp drum machine and relaxed groove"),
("Hollywood Soundtrack","American cinematic soundtrack style, sweeping symphonic orchestra, brass, strings and dramatic percussion"),
("American Folk","American folk instrumental, acoustic guitar picking, fiddle, mandolin and gentle upright bass"),
("Surf Rock","surf rock instrumental, spring-reverb electric guitar lead, punchy bass and driving acoustic drum kit"),
("Gospel","American gospel-style arrangement, expressive organ, piano, bass, handclaps and rich choir harmonies"),
]),
("Canada","🇨🇦","North American","Canadian",[
("Acadian Folk","Acadian folk-inspired fiddle and accordion melody, acoustic guitar, lively dance rhythm"),
("Quebec Folk","Québécois traditional-inspired fiddle, accordion, foot-tapping percussion and acoustic guitar"),
("Canadian Indie Rock","melodic indie rock, textured guitars, warm bass, live drums and atmospheric keyboard layers"),
("Country Folk","acoustic country folk, fingerpicked guitar, fiddle, pedal steel and gentle rhythm"),
]),
("Mexico","🇲🇽","Latin American","Mexican",[
("Mariachi","traditional mariachi-inspired melody, trumpets, violins, vihuela, guitarrón bass and lively strumming"),
("Norteño","Mexican norteño-inspired accordion lead, bajo sexto rhythm guitar and energetic polka-like bass"),
("Ranchera","expressive ranchera arrangement, mariachi strings, trumpet flourishes and acoustic guitar"),
("Banda","Mexican banda-inspired brass ensemble, clarinet melody, tuba bass and energetic tambora percussion"),
("Son Jarocho","son jarocho-inspired jarana and requinto plucked melodies, harp and rhythmic footwork"),
]),
("Brazil","🇧🇷","Latin American","Brazilian Brasil",[
("Bossa Nova","intimate Brazilian bossa nova, nylon-string guitar, jazz chords, gentle bass and understated percussion"),
("Samba","Brazilian samba arrangement, surdo, tamborim, cavaquinho and buoyant melodic rhythm"),
("Choro","lively Brazilian choro instrumental, flute, cavaquinho, seven-string guitar and pandeiro"),
("Forró","Brazilian forró-style accordion melody, zabumba drum, triangle and festive dance rhythm"),
("MPB","Brazilian popular music-inspired arrangement, lyrical guitar, warm piano, sophisticated harmonies and soft percussion"),
("Brazilian Funk","Brazilian baile funk-inspired electronic dance groove, syncopated beat, punchy low end and bright synth melody"),
]),
("Argentina","🇦🇷","Latin American","Argentine Argentinian",[
("Tango","Argentine tango, expressive bandoneon, piano, violins and double bass with dramatic phrasing"),
("Milonga","lively milonga, rhythmic guitar, bandoneon and nimble melodic accents"),
("Zamba Folk","Argentine zamba folk-inspired acoustic guitar and bombo legüero, graceful melody"),
("Chacarera","Argentine chacarera folk dance, guitar, violin and bombo legüero, interlocking rhythmic accents"),
]),
("Colombia","🇨🇴","Latin American","Colombian",[
("Cumbia","Colombian cumbia-inspired accordion, gaitas, tambora, guacharaca and syncopated dance rhythm"),
("Vallenato","vallenato-style accordion lead, caja drum and guacharaca accompaniment"),
("Champeta","Colombian champeta-inspired electric guitar hooks, lively bass and energetic coastal percussion"),
]),
("Peru","🇵🇪","Latin American","Peruvian",[
("Andean Folk","Peruvian Andean-inspired quena flute, panpipes, charango and bombo drum"),
("Marinera","Peruvian marinera-inspired guitar, cajón, handclaps and graceful dance rhythm"),
("Huayno","Andean huayno-inspired melodic charango, harp, quena and lively percussion"),
]),
("Chile","🇨🇱","Latin American","Chilean",[
("Cueca","Chilean cueca-inspired guitar, accordion, handclaps and rhythmic dance phrasing"),
("Nueva Canción","Chilean nueva canción-inspired acoustic guitar, charango, quena and intimate folk accompaniment"),
("Chilean Folk Ballad","lyrical Chilean acoustic folk arrangement, fingerpicked guitar and warm melodic strings"),
]),
("Venezuela","🇻🇪","Latin American","Venezuelan",[
("Joropo","Venezuelan joropo-inspired harp, cuatro and maracas, rapid rhythmic strumming"),
("Gaita Zuliana","Venezuelan gaita-inspired cuatro, furro, maracas and layered festive percussion"),
("Venezuelan Waltz","expressive Venezuelan vals instrumental, cuatro, guitar and lyrical melody"),
]),
("Jamaica","🇯🇲","Caribbean","Jamaican",[
("Reggae Roots","Jamaican roots reggae, offbeat guitar, deep bass, organ and one-drop drums"),
("Dub","Jamaican dub production, echoing bassline, spacious drums, offbeat guitar and tape-delay textures"),
("Ska","Jamaican ska-inspired upbeat brass, walking bass, brisk drums and guitar upstrokes"),
("Dancehall","modern Jamaican dancehall-inspired rhythmic electronic drums, deep bass and catchy syncopated melody"),
]),
("Cuba","🇨🇺","Caribbean","Cuban",[
("Son Cubano","Cuban son, tres guitar melody, clave, bongo, maracas and tumbao bass"),
("Mambo","Cuban mambo-style brass riffs, piano montuno, bass, congas and timbales"),
("Bolero","romantic Cuban bolero-inspired acoustic guitar, expressive melody and soft hand percussion"),
("Afro-Cuban Jazz","Afro-Cuban jazz, syncopated piano, expressive brass, upright bass and layered congas"),
]),
("Dominican Republic","🇩🇴","Caribbean","Dominican",[
("Bachata","Dominican bachata-inspired requinto guitar lead, rhythm guitar, bongos, güira and bass"),
("Merengue","Dominican merengue-style accordion or brass melody, tambora and güira with brisk dance rhythm"),
]),
("Trinidad and Tobago","🇹🇹","Caribbean","Trinidadian Tobagonian Trinidad Tobago",[
("Calypso","Trinidadian calypso-inspired acoustic guitar, steelpan and light Caribbean percussion"),
("Soca","Trinidadian soca dance-inspired energetic electronic percussion, brass hooks and driving bass"),
("Steelpan Ensemble","melodic Trinidadian steelpan ensemble, layered tuned pans and rhythmic percussion"),
]),
("United Kingdom","🇬🇧","European","UK Britain British England English Scotland Scottish Wales Welsh",[
("Britpop","British Britpop-inspired jangly electric guitars, melodic bass and live acoustic drums"),
("British Indie Rock","layered British indie rock guitars, energetic rhythm section and distinctive melodic hook"),
("UK Garage","UK garage-inspired shuffled two-step drums, warm bass, chopped keyboard chords and bright melodic lead"),
("Drum and Bass","British drum and bass-inspired fast breakbeats, sub bass and atmospheric synth melody"),
("English Folk","English traditional folk-inspired fiddle, acoustic guitar, concertina and gentle dance rhythms"),
("Scottish Folk","Scottish fiddle melodies, smallpipe textures, acoustic guitar and lively traditional rhythmic phrasing"),
("Welsh Harp","Welsh harp-inspired lyrical solo harp melody, flowing arpeggios and warm acoustic resonance"),
("British Brass Band","British brass band-inspired cornet melody, euphonium, trombones, tubas and concert percussion"),
]),
("Ireland","🇮🇪","European","Irish",[
("Irish Reel","Irish traditional reel, lively fiddle, tin whistle, bouzouki and bodhrán"),
("Irish Ballad","gentle Irish folk ballad arrangement, expressive fiddle, acoustic guitar and harp"),
("Uilleann Pipes","Irish uilleann pipes lead, ornamented melody, gentle guitar and traditional rhythmic accompaniment"),
]),
("Germany","🇩🇪","European","German Deutschland Deutsch",[
("German Classical","German Romantic-era inspired orchestral arrangement, rich strings, French horns, expressive woodwinds and dramatic harmonic development"),
("Baroque Organ","German Baroque-inspired pipe organ instrumental, melodic counterpoint, sustained bass and intricate instrumentation"),
("German Folk","traditional German folk-inspired accordion, clarinet, zither, acoustic guitar and lively dance rhythm"),
("Schlager","German Schlager-inspired melodic pop, bright keyboards, acoustic guitar, rhythmic bass and upbeat drums"),
("Neue Deutsche Welle","German new wave-inspired punchy synth melody, minimal guitar and electronic drums"),
("Krautrock","German krautrock-inspired motorik rhythm, hypnotic bass, layered electric guitar and vintage analog synths"),
("Industrial Metal","German industrial metal-inspired heavy rhythmic guitar riffs, electronic textures and powerful drums"),
("Berlin Techno","Berlin techno-inspired driving four-on-the-floor kick, dark synth sequences, metallic percussion and hypnotic repetition"),
("German Trance","melodic German trance-inspired soaring synthesizers, rolling bass and energetic electronic drums"),
]),
("Russia","🇷🇺","European","Russian",[
("Russian Romantic Classical","Russian Romantic orchestral-inspired music, lyrical strings, expressive piano, sweeping harmonies and dramatic brass"),
("Russian Folk","Russian folk-inspired balalaika and domra melodies, bayan accordion and lively folk dance rhythms"),
("Balalaika Only","solo balalaika, bright plucked triangular lute melody, tremolo and rhythmic strumming, balalaika only"),
("Russian Choir","Russian choral-inspired deep bass harmonies, resonant mixed choir and sustained lyrical phrasing"),
("Soviet-Era Film Score","retro Soviet-era cinematic arrangement, rich orchestral strings, piano, woodwinds and nostalgic melodic harmonies"),
("Russian Romance","Russian romance-inspired lyrical melody, acoustic guitar, piano and expressive string accompaniment"),
("Russian Post-Punk","Russian post-punk-inspired cold atmospheric guitars, driving bass, dark synths and steady drums"),
("Russian Dance Pop","Russian dance-pop-inspired melodic synthesizer hooks, contemporary electronic beat and warm chord progression"),
]),
("Spain","🇪🇸","European","Spanish España Espana",[
("Flamenco Guitar","solo Spanish flamenco nylon-string guitar, expressive melodic runs, rasgueado strumming and dynamic accents"),
("Flamenco Ensemble","Spanish flamenco-inspired guitar lead, palmas handclaps, cajón and intense rhythmic compás"),
("Spanish Classical Guitar","Spanish classical guitar arrangement, lyrical fingerstyle melody, elegant arpeggios and expressive rubato"),
("Spanish Rumba","rumba flamenca-inspired bright strummed guitar, handclaps and lively percussion"),
("Spanish Pasodoble","pasodoble-inspired brass ensemble, trumpet lead, snare rolls and dramatic march rhythm"),
("Spanish Pop","contemporary Spanish pop arrangement, guitar hook, modern keyboards, bass and dance-pop percussion"),
("Spanish Guitar + Orchestra","Spanish nylon-string guitar lead with sweeping cinematic strings, woodwinds and restrained orchestral percussion"),
]),
("France","🇫🇷","European","French",[
("French Chanson","French chanson-inspired lyrical melody, accordion, piano, acoustic guitar and warm strings"),
("Paris Cafe Jazz","Parisian cafe jazz, accordion, gypsy jazz guitar, upright bass and relaxed swing"),
("French Impressionist Piano","French Impressionist-inspired solo piano, fluid arpeggios, subtle colors and delicate harmonic shifts"),
("French House","French house-inspired filtered disco guitar, sampled-style chords, funky bass and four-on-the-floor drums"),
("French Film Score","intimate French cinema-inspired music, piano, accordion, strings and gentle melodic themes"),
]),
("Italy","🇮🇹","European","Italian",[
("Italian Opera Orchestra","Italian opera-inspired expressive orchestral accompaniment, soaring melody, dramatic strings, brass and rich harmonies"),
("Italian Mandolin","Italian mandolin lead, bright plucked tremolo, acoustic guitar and gentle dance rhythm"),
("Italian Classical","Italian Baroque-inspired violin and harpsichord, elegant counterpoint, continuo and lively phrasing"),
("Italo Disco","Italo disco-inspired synthesizer hooks, pulsing electronic bass and vintage drum machine"),
("Italian Cinema","Italian cinematic score-inspired expressive strings, piano, classical guitar and grand melodic phrasing"),
]),
("Portugal","🇵🇹","European","Portuguese",[
("Fado","Portuguese fado-inspired Portuguese guitar lead, classical guitar and expressive bittersweet melodic phrasing"),
("Portuguese Folk","Portuguese folk-inspired accordion, cavaquinho and rhythmic acoustic accompaniment"),
("Portuguese Guitar Solo","solo Portuguese twelve-string guitar, intricate resonant plucked notes and lyrical ornaments"),
]),
("Netherlands","🇳🇱","European","Dutch Holland",[
("Dutch Trance","uplifting Dutch trance-inspired soaring synth lead, rolling bass and driving electronic beat"),
("Dutch Hardstyle","Dutch hardstyle-inspired strong distorted kicks, energetic synth melodies and dramatic builds"),
("Dutch Folk","Dutch folk-inspired accordion and fiddle, acoustic guitar, bright dance rhythm"),
]),
("Belgium","🇧🇪","European","Belgian Flemish",[
("Belgian New Beat","Belgian new beat-inspired slow club rhythms, dark synth sequences and heavy electronic bass"),
("Belgian Chanson","Belgian francophone chanson-inspired expressive piano, accordion and lyrical strings"),
("Belgian Techno","Belgian techno-inspired driving percussion, pulsing synth ostinato and spacious club textures"),
]),
("Austria","🇦🇹","European","Austrian Vienna Viennese",[
("Viennese Waltz","Viennese waltz, elegant violin melody, sweeping strings and graceful triple-meter rhythm"),
("Austrian Classical","Viennese classical-inspired chamber orchestra, balanced melodic phrasing, woodwinds and strings"),
("Alpine Folk","Austrian Alpine folk-inspired accordion, zither and brass, lively dance rhythm"),
]),
("Switzerland","🇨🇭","European","Swiss",[
("Alpine Ländler","Swiss Alpine Ländler-inspired accordion, clarinet and double bass in a graceful dance meter"),
("Alphorn Pastoral","resonant alphorn-inspired pastoral melody, mountain-like spaciousness and gentle acoustic harmony"),
("Swiss Folk","Swiss folk-inspired hammered dulcimer, fiddle and accordion, lilting rhythmic phrasing"),
]),
("Sweden","🇸🇪","European","Swedish",[
("Swedish Pop","melodic Swedish pop-inspired synth chords, polished vocal-style lead, punchy drums and bass"),
("Swedish Folk","Swedish folk-inspired nyckelharpa, fiddle melody and acoustic rhythmic drones"),
("Scandinavian Metal","Swedish melodic metal-inspired harmonized electric guitar leads, driving drums and powerful bass"),
]),
("Norway","🇳🇴","European","Norwegian",[
("Hardanger Fiddle","Norwegian Hardanger fiddle lead, resonant sympathetic strings and traditional dance phrasing"),
("Norwegian Folk","Nordic Norwegian folk-inspired fiddle, wooden flute, frame drum and spacious drones"),
("Atmospheric Black Metal","Norwegian atmospheric black-metal-inspired tremolo guitars, dark harmony and intense drumming"),
]),
("Finland","🇫🇮","European","Finnish",[
("Kantele Only","solo Finnish kantele, delicate plucked zither melody, resonant strings and gentle rhythmic movement"),
("Finnish Tango","Finnish tango-inspired accordion, lyrical strings, piano and bittersweet dance rhythm"),
("Symphonic Metal","Finnish symphonic-metal-inspired soaring melody, orchestral strings, heavy guitars and drums"),
]),
("Denmark","🇩🇰","European","Danish",[
("Danish Folk Dance","Danish folk-inspired fiddle, accordion and lively acoustic dance accompaniment"),
("Danish Indie Pop","bright Danish indie-pop-inspired guitars, warm keyboards and crisp rhythm section"),
]),
("Iceland","🇮🇸","European","Icelandic",[
("Icelandic Ambient","spacious ambient instrumental, evolving textures, soft piano, bowed strings and sparse melodic motifs"),
("Icelandic Folk","Icelandic folk-inspired acoustic melody, intimate fiddle, gently plucked strings and restrained rhythm"),
("Icelandic Post-Rock","atmospheric post-rock-inspired swelling guitars, bowed textures and expansive drum crescendos"),
]),
("Poland","🇵🇱","European","Polish",[
("Polish Mazurka","Polish mazurka-inspired piano, expressive triple meter, subtle rhythmic accents and folk melody"),
("Polish Polonaise","Polish polonaise-inspired orchestral melody, stately dance rhythm and elegant strings"),
("Polish Folk","Polish folk-inspired fiddle, accordion, clarinet and energetic dance accompaniment"),
]),
("Ukraine","🇺🇦","European","Ukrainian",[
("Bandura Only","solo Ukrainian bandura, flowing plucked-string melody and intricate arpeggios"),
("Ukrainian Folk","Ukrainian folk-inspired bandura, sopilka flute, fiddle and rhythmic acoustic accompaniment"),
("Ukrainian Choral","Ukrainian folk-choral-inspired layered vocal harmonies, expressive melodic phrasing and natural resonance"),
]),
("Czechia","🇨🇿","European","Czech Czech Republic Bohemia",[
("Bohemian Polka","Czech Bohemian polka-inspired accordion, clarinet, brass and brisk dance rhythm"),
("Czech Chamber Classical","Czech Romantic-inspired chamber strings, lyrical melody and flowing piano accompaniment"),
("Moravian Folk","Moravian folk-inspired violin, cimbalom, clarinet and agile dance rhythms"),
]),
("Hungary","🇭🇺","European","Hungarian",[
("Csárdás","Hungarian csárdás-inspired virtuoso violin, cimbalom and contrasting slow and fast dance rhythms"),
("Hungarian Folk","Hungarian folk-inspired fiddle, viola, double bass and expressive ornamentation"),
("Hungarian Classical","Hungarian Romantic-inspired piano and orchestral strings, dramatic melodies and folk-inflected rhythmic gestures"),
]),
("Romania","🇷🇴","European","Romanian",[
("Romanian Doina","Romanian doina-inspired free-flowing expressive flute or violin melody, sparse accompaniment"),
("Romanian Folk Dance","Romanian folk-inspired violin, cimbalom, accordion and energetic circle-dance rhythm"),
("Pan Flute Solo","solo Romanian nai pan flute, lyrical breathy melody and expressive ornamentation"),
]),
("Serbia","🇷🇸","European","Serbian",[
("Serbian Brass","Serbian Balkan brass-inspired trumpet lead, tuba bass and dynamic percussion"),
("Serbian Kolo","Serbian kolo folk dance, accordion, violin and brisk rhythmic accompaniment"),
]),
("Bulgaria","🇧🇬","European","Bulgarian",[
("Bulgarian Folk Choir","Bulgarian folk choir-inspired close vocal harmonies and expressive irregular rhythmic phrasing"),
("Bulgarian Folk Dance","Bulgarian folk-inspired kaval flute, gaida bagpipe, tambura and asymmetric percussion"),
]),
("Greece","🇬🇷","European","Greek",[
("Rebetiko","Greek rebetiko-inspired bouzouki, baglamas, acoustic guitar and expressive melodic phrasing"),
("Greek Folk Dance","Greek folk-inspired clarinet, bouzouki, violin and energetic dance percussion"),
("Greek Ballad","Greek ballad-inspired acoustic guitar, bouzouki melody and warm string harmonies"),
]),
("Croatia","🇭🇷","European","Croatian",[
("Tamburica","Croatian tamburica-inspired plucked string ensemble, layered melodies and lively folk rhythm"),
("Dalmatian Klapa","Dalmatian klapa-inspired a cappella ensemble, expressive close vocal harmonies"),
]),
("Türkiye","🇹🇷","Middle Eastern","Turkey Turkish Turkiye",[
("Turkish Folk","traditional Turkish folk-inspired bağlama lead, kaval flute, rhythmic frame drums"),
("Turkish Classical","Turkish classical-inspired oud, tanbur, ney, kanun and ornamented melodic phrasing"),
("Anatolian Rock","Anatolian rock-inspired electric bağlama and guitar melodies, vintage keyboards, bass and live drums"),
("Turkish Pop","modern Turkish pop-inspired expressive melodic hook, synths, acoustic string colors and dance percussion"),
]),
("Iran","🇮🇷","Middle Eastern","Iranian Persian Persia",[
("Persian Classical","Persian classical-inspired tar, setar, santur, ney and tombak, lyrical ornamented melody"),
("Santur Only","solo Persian santur, delicate hammered string melody, shimmering rhythmic patterns"),
("Persian Pop","modern Persian pop-inspired expressive melody, warm keyboards, guitar and rhythmic percussion"),
]),
("Iraq","🇮🇶","Middle Eastern","Iraqi",[
("Iraqi Maqam","Iraqi maqam-inspired expressive melodic phrasing, santur, joza and restrained hand percussion"),
("Oud Solo","solo oud, resonant plucked melody, ornamented phrases and gentle rhythmic picking"),
]),
("Saudi Arabia","🇸🇦","Middle Eastern","Saudi Arabian Saudi",[
("Khaleeji","Gulf Khaleeji-inspired arrangement, oud, handclaps, layered Gulf percussion and lyrical melody"),
("Saudi Folk","Saudi folk-inspired rhythmic hand drums, oud and expressive call-and-response phrasing"),
]),
("Lebanon","🇱🇧","Middle Eastern","Lebanese",[
("Lebanese Dabke","Levantine dabke-inspired reed lead, hand drums and energetic repeated folk melody"),
("Lebanese Pop","Lebanese Arabic-pop-inspired arrangement, oud colors, contemporary synth chords and darbuka rhythms"),
]),
("Israel","🇮🇱","Middle Eastern","Israeli",[
("Israeli Folk","Israeli folk-inspired acoustic guitar, accordion, woodwind melody and communal dance rhythm"),
("Mizrahi Pop","Mizrahi-pop-inspired ornamented lead, oud and violin colors, modern percussion and keyboards"),
]),
("Egypt","🇪🇬","Middle Eastern","Egyptian",[
("Egyptian Classical","Egyptian Arabic classical-inspired orchestral strings, oud, qanun, ney and expressive melodic improvisation"),
("Egyptian Shaabi","Egyptian shaabi-inspired lively keyboard melody, darbuka patterns, bass and celebratory groove"),
("Mahraganat","Egyptian mahraganat-inspired energetic electronic rhythm, punchy bass and bright synth motifs"),
]),
("Morocco","🇲🇦","African","Moroccan",[
("Gnawa","Moroccan Gnawa-inspired guembri bass, metallic qraqeb and cyclical rhythmic phrases"),
("Moroccan Andalusi","Moroccan Andalusi-inspired oud, bowed strings, qanun and elegant rhythmic patterns"),
("Moroccan Chaabi","Moroccan chaabi-inspired rhythmic hand drums, violin, oud and festive folk melody"),
]),
("Algeria","🇩🇿","African","Algerian",[
("Rai","Algerian raï-inspired expressive synth or reed melody, bass, lively percussion and contemporary production"),
("Chaabi","Algerian chaabi-inspired mandole melody, qanun and hand percussion"),
]),
("Tunisia","🇹🇳","African","Tunisian",[
("Malouf","Tunisian malouf-inspired oud, qanun, violin and ornate rhythmic melody"),
("Tunisian Mezoued","Tunisian mezoued-inspired lively bagpipe melody, hand drums and dance rhythm"),
]),
("Nigeria","🇳🇬","African","Nigerian",[
("Afrobeat","Nigerian Afrobeat-inspired live band, interlocking guitars, driving bass, brass and layered percussion"),
("Afrobeats","modern Nigerian Afrobeats-inspired syncopated beat, bright melodic plucks and rounded bass"),
("Juju","Nigerian juju-inspired interlocking guitar parts, talking drum and rhythmic bass"),
("Fuji","Yoruba fuji-inspired layered talking drums, percussion and expressive call-and-response phrasing"),
]),
("Ghana","🇬🇭","African","Ghanaian",[
("Highlife","Ghanaian highlife-inspired bright guitar melody, warm brass, bass and buoyant percussion"),
("Hiplife","Ghanaian hiplife-inspired hip-hop grooves, highlife melodic guitar colors and punchy drums"),
("Kpanlogo","Ghanaian kpanlogo-inspired hand drum ensemble, bell patterns and lively rhythmic interplay"),
]),
("Senegal","🇸🇳","African","Senegalese",[
("Mbalax","Senegalese mbalax-inspired sabar and tama percussion, bright electric guitar and lively melodic groove"),
("Senegalese Kora","kora-led West African instrumental, flowing harp-lute melodies, gentle percussion"),
]),
("Mali","🇲🇱","African","Malian",[
("Malian Desert Blues","Malian guitar-led desert blues-inspired repeated motifs, spacious bass and calabash percussion"),
("Malian Kora","Malian kora melody, flowing layered string phrases, soft acoustic accompaniment"),
("Malian Balafon","West African wooden balafon lead, interlocking melodic percussion patterns and warm acoustic bass"),
]),
("Ethiopia","🇪🇹","African","Ethiopian",[
("Ethio-Jazz","Ethiopian jazz-inspired pentatonic lead melody, saxophone, electric piano and syncopated drums"),
("Krar Music","Ethiopian krar lyre-inspired plucked melody, gentle percussion and pentatonic phrasing"),
]),
("Kenya","🇰🇪","African","Kenyan",[
("Benga","Kenyan benga-inspired interwoven electric guitar melodies, buoyant bass and rhythmic drums"),
("Kenyan Pop","contemporary Kenyan pop-inspired bright guitar, rhythmic synth melody and syncopated percussion"),
]),
("South Africa","🇿🇦","African","South African",[
("Amapiano","South African amapiano, log drum bass, mellow piano chords, shakers and spacious dance groove"),
("Gqom","South African gqom-inspired dark percussive club rhythm, deep bass and sparse electronic motifs"),
("Mbaqanga","South African mbaqanga-inspired guitar rhythms, bright saxophone textures, melodic bass and lively drums"),
("South African Choral","South African choral-inspired layered a cappella harmonies, rhythmic vocal phrasing"),
]),
("DR Congo","🇨🇩","African","Democratic Republic of the Congo Congolese Congo Kinshasa DRC",[
("Soukous","Congolese soukous-inspired bright fast guitar riffs, melodic bass and energetic dance percussion"),
("Congolese Rumba","Congolese rumba-inspired interlocking guitar melodies, warm bass and Afro-Cuban-influenced rhythm"),
]),
("Tanzania","🇹🇿","African","Tanzanian",[
("Taarab","East African taarab-inspired oud, violin, accordion and rhythmic hand percussion"),
("Bongo Flava","Tanzanian bongo flava-inspired melodic pop hooks, modern beats and rounded bass"),
]),
("Pakistan","🇵🇰","South Asian","Pakistani",[
("Pakistani Ghazal","Pakistani ghazal-inspired lyrical melody, harmonium, tabla and sensitive string accompaniment"),
("Pakistani Qawwali","qawwali-inspired harmonium, expressive sustained melodic phrases, dholak and rhythmic handclaps"),
("Pakistani Pop","contemporary Pakistani pop-inspired acoustic guitar, rich harmonies, electronic percussion and melodic hooks"),
("Pashto Folk","Pashto folk-inspired rubab lead, rhythmic hand percussion and expressive folk phrasing"),
]),
("Bangladesh","🇧🇩","South Asian","Bangladeshi Bengali",[
("Baul Folk","Bengali Baul-inspired ektara and dotara plucked melodies, dhol and intimate folk phrasing"),
("Bengali Film Music","Bangladeshi film soundtrack-inspired lyrical melody, flute, acoustic guitar, strings and soft tabla"),
]),
("Nepal","🇳🇵","South Asian","Nepalese Nepali",[
("Nepali Folk","Nepali folk-inspired sarangi, madal drum and bamboo flute, lyrical mountain folk melodies"),
("Nepali Acoustic Pop","intimate Nepali acoustic pop-inspired guitar melody, soft madal rhythms and gentle strings"),
]),
("Sri Lanka","🇱🇰","South Asian","Sri Lankan Ceylon",[
("Sri Lankan Folk","Sri Lankan folk-inspired flute, expressive melodic phrasing and rhythmic hand drums"),
("Baila","Sri Lankan baila-inspired upbeat dance rhythm, bright guitar, keyboards and percussion"),
]),
("Thailand","🇹🇭","Southeast Asian","Thai",[
("Thai Classical","Thai classical-inspired ranat xylophone, pi reed flute, gong circles and traditional percussion"),
("Luk Thung","Thai luk thung-inspired lyrical melody, electronic keyboard, guitar and folk rhythmic colors"),
("Thai Pop","Thai pop-inspired polished synth hooks, contemporary percussion and expressive lead melody"),
]),
("Indonesia","🇮🇩","Southeast Asian","Indonesian Java Javanese Bali Balinese",[
("Javanese Gamelan","Javanese gamelan-inspired bronze metallophones, bonang, large gongs and kendang, cyclical melodic patterns"),
("Balinese Gamelan","Balinese gamelan-inspired shimmering interlocking metallophones, gong accents and lively dynamics"),
("Dangdut","Indonesian dangdut-inspired kendang rhythms, bright flute phrases, keyboards and dancing bass"),
("Keroncong","Indonesian keroncong-inspired small plucked guitars, cello, flute and gentle lilting rhythm"),
]),
("Vietnam","🇻🇳","Southeast Asian","Vietnamese Viet Nam",[
("Dan Tranh","Vietnamese đàn tranh zither, delicate plucks, bent notes and expressive melody"),
("Dan Bau","solo Vietnamese đàn bầu, expressive monochord harmonics and smoothly bending melody"),
("V-Pop","Vietnamese pop-inspired lyrical keyboard hooks, polished drums, bass and warm textures"),
]),
("Philippines","🇵🇭","Southeast Asian","Filipino Philippine Pinoy",[
("Kundiman","Filipino kundiman-inspired lyrical acoustic guitar, piano and tender melodic strings"),
("Rondalla","Filipino rondalla-inspired plucked bandurria and guitar ensemble, bright melodic interplay"),
("OPM Pop Ballad","Original Pilipino Music-inspired emotional pop ballad, piano, acoustic guitar, warm strings and soft drums"),
]),
("Malaysia","🇲🇾","Southeast Asian","Malaysian Malay",[
("Zapin","Malay zapin-inspired gambus plucked melody, marwas drums and lively dance rhythm"),
("Malaysian Pop Ballad","Malaysian pop ballad-inspired piano, guitar, warm strings and gentle rhythmic accompaniment"),
]),
("Singapore","🇸🇬","Southeast Asian","Singaporean",[
("Singapore Mandopop","Singapore Mandopop-inspired piano ballad, contemporary pop rhythm, expressive melodic harmonies"),
("Singapore Indie Pop","bright indie-pop-inspired guitar, modern keyboards and crisp electronic percussion"),
]),
("Mongolia","🇲🇳","Central and Northern Asian","Mongolian",[
("Morin Khuur","Mongolian morin khuur horsehead fiddle lead, expressive bowed phrases and spacious acoustic resonance"),
("Mongolian Throat Singing","Mongolian khöömei-inspired overtone singing, morin khuur and sustained resonant drones"),
]),
("Kazakhstan","🇰🇿","Central and Northern Asian","Kazakh Kazakhstani",[
("Dombra Only","solo Kazakh dombra, bright plucked melody, rapid strumming and intricate rhythmic phrasing"),
("Kazakh Folk","Kazakh folk-inspired dombra lead, bowed strings and traditional melodic ornaments"),
]),
("Australia","🇦🇺","Oceania","Australian Aussie",[
("Australian Pub Rock","Australian pub-rock-inspired electric guitar riffs, driving bass and raw live drum kit"),
("Australian Acoustic Folk","Australian acoustic folk-inspired fingerpicked guitar, fiddle and intimate harmonic melody"),
("Australian Psychedelic Rock","Australian psychedelic-rock-inspired layered guitar effects, warm organ, bass and energetic drums"),
]),
("New Zealand","🇳🇿","Oceania","NZ Aotearoa Kiwi",[
("New Zealand Dub","New Zealand dub-inspired spacious bass groove, offbeat guitar, echo effects and relaxed drums"),
("New Zealand Indie Pop","New Zealand indie-pop-inspired shimmering guitars, melodic bass and understated rhythm section"),
("New Zealand Cinematic","expansive cinematic instrumental, lyrical strings, piano, woodwinds and spacious dramatic harmonies"),
]),
]

COUNTRY_PRESETS = {
    f"{country} - {style}": prompt
    for country, _flag, _region, _aliases, styles in COUNTRIES
    for style, prompt in styles
}
COUNTRY_CATEGORIES = [
    {"name": country, "flag": flag, "region": region, "aliases": aliases}
    for country, flag, region, aliases, _styles in COUNTRIES
]
