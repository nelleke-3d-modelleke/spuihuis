# Het Spuihuis, Spui 1, Bergen op Zoom - FreeCAD

<a href="https://nelleke-3d-modelleke.github.io/spuihuis/"><img src="https://raw.githubusercontent.com/nelleke-3d-modelleke/.github/main/profile/beeld/logo.png" align="right" width="130" alt="Nelleke 3D Modelleke"></a>

**[Vlieg rond dit model in je browser](https://nelleke-3d-modelleke.github.io/spuihuis/)**

![spuihuis](renders/plein.png)


Buitenkant van het Spuihuis (rijksmonument 9243) aan de voormalige haven, met het witte huis ernaast (Rijkebuurtstraat 32, zelfde monumentnummer).

- `model/Spuihuis.FCStd` - model (mm, x = langs de voorgevel van links naar rechts, y = naar achteren, z 0 = plein = NAP + 4,7 m).
- `scripts/bouw.sh` - bouwt het model opnieuw (ca. 5 s; FreeCAD moet draaien). OVERSCHRIJFT het FCStd: document eerst sluiten. Daarna in FreeCAD `scripts/inkleuren.py` draaien.
- `scripts/bouw_spuihuis.py` - alle maten; `bekleding.py` en `gereedschap.py` zijn gedeelde functies uit de eerdere modellen.
- `scripts/renders.sh` - alle vaste beelden; `render.sh --camera voorgevel|plein|toren|...` voor een los beeld.
- Groep `4 Zonwering (markiezen)` verbergen laat de gevel zonder markiezen zien.

## Herkomst maten
- Laserhoogtemeting AHN (0,5 m raster) en BAG-omtrek: plattegrond, daken, toren. Controle: `python3 scripts/controle_hoogte.py scripts/lokaal`.
- Kleurenfoto's en RCE-foto's (+-0,1 a 0,2 m): indeling voorgevel, pilasters, hoofdgestel, fronton, klok, toren, ingang, markiezen.
- Aangenomen: ramen in de achtergevels (deels naar RCE 20033422), aanbouw en rechterzijgevel van het witte huis, muurdiktes, maten van de twee klokken, bestrating van het plein. Het interieur is niet gemodelleerd.
- De toestand is die van de recente foto's. Op RCE 20033422 loopt het water aan de achterkant nog onder het huis door; dat is niet getekend.

## Bronnen
- Monumentenregister 9243: https://monumentenregister.cultureelerfgoed.nl/monumenten/9243 (voorgevel XVIII B, overige gevels ouder metselwerk, mogelijk XVI; klokken van Georgius Waghevens en, uit 1723, Jan Albert de Grave).
- Foto's in `referentie/` komen van Wikimedia Commons; maker en licentie per foto staan in `referentie/commons.json`.

## Renders
Buurpanden (3D BAG, ramen en kleuren verzonnen), bomen, olijfbomen, gevallen blad en wolken zijn aankleding in `render.py` en zitten niet in het FreeCAD-model.

## Licentie
[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.nl): vrij te gebruiken en aan te passen met naamsvermelding (*nelleke-3d-modelleke*), niet commercieel. Gemaakt met hulp van Claude.

Uitgezonderd zijn gegevens van anderen, die hun eigen voorwaarden houden: hoogtekaart AHN en BAG (open data), luchtfoto's van Beeldmateriaal.nl via PDOK (CC BY 4.0, uitsnede) en buurpanden 3DBAG (CC BY 4.0, 3D geoinformation / 3DGI).

De foto's in `referentie/` zijn niet opgenomen, omdat de rechten bij de makers liggen. Herkomst en licentie van de Commons-foto's staan in `referentie/commons.json`.

## Bijwerken
Het FreeCAD-bestand in `model/` is de bron. Na een push leest GitHub het opnieuw in en werkt het de [pagina op de site](https://nelleke-3d-modelleke.github.io/spuihuis/) bij, met de 3D-weergave. De beelden in `renders/` maak je zelf opnieuw met de [tooling](https://github.com/nelleke-3d-modelleke/tooling) (`scene`, daarna `render` of `renders`); FreeCAD en Blender zitten daarin. Let op: `bouw` maakt het model opnieuw uit de scripts en overschrijft wijzigingen die met de hand in FreeCAD zijn gedaan.
