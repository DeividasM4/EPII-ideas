# Transcript: Low-dose X-ray imaging with perovskite films

Speaking notes for `main.pdf`, one section per slide. About 12 to 14 minutes at a normal pace.

Primary source: Z. Liu, J. Pang, Z. Zhou et al., "Ultralow-dose X-ray imaging enabled by vertically homogeneous perovskite films", *National Science Review* 13 (15), nwag391 (2026), [doi:10.1093/nsr/nwag391](https://doi.org/10.1093/nsr/nwag391), open access under CC BY 4.0. Numbers in this talk are as reported by its authors unless stated otherwise.

---

## Slide 1. Title

This talk is about a way to take X-ray images with much less radiation. The work comes from a group at Huazhong University of Science and Technology and was published in National Science Review in 2026.

The image on the right is a bat, taken with their detector. Keep it in mind, because I will come back to how it was made.

The short version of the result is this. Perovskite X-ray detectors have been promising for a decade, but as imaging arrays they have been noisy. The authors argue that the noise comes from the film not being the same from top to bottom, and they show a simple change in how the film is annealed that removes most of it.

## Slide 2. Two ways to turn X-rays into charge

First, what is in use today. There are two kinds of flat-panel detector.

On the left is the indirect kind, which is what most hospital panels use. The X-ray hits a scintillator, usually caesium iodide, which gives off visible light. A photodiode array underneath turns the light into charge. It works well, but the light spreads sideways before it reaches the photodiode, which blurs the image.

On the right is the direct kind. A thick semiconductor absorbs the X-ray and creates charge directly, and an electric field pulls that charge straight down to the pixel. The commercial material is amorphous selenium. Selenium is a light element, so it only absorbs well at the low energies used in mammography.

The table gives the dose per frame that the paper quotes for each: about one to four microgray for scintillator panels, nine to fifteen for selenium, and around twenty-five for earlier perovskite panels. The context is that a single CT scan can deliver up to eight millisievert, which is one to three years of natural background. So everyone wants a lower dose per frame, and what stops them is detector noise.

## Slide 3. Why halide perovskites are candidates

Halide perovskites are the material people hope will make direct detection work at general radiography energies.

There are three reasons. They contain lead and iodine, which are heavy, so a film half a millimetre thick stops about ninety-six percent of a beam with a mean energy of 42.6 kiloelectronvolts. They produce a lot of charge per unit of dose, orders of magnitude more than a scintillator. And they are made from solution at low temperature, which the electronics underneath can tolerate. The photograph shows one of the authors' thick films on a substrate about ten centimetres across.

The catch is in the last bullet. On paper perovskites should beat everything, but real perovskite imaging arrays have needed more dose per frame than the panels they were meant to replace. This paper asks why.

## Slide 4. With few photons, where they stop matters

The answer starts with counting photons.

At a normal clinical exposure of 1.25 microgray, a pixel a tenth of a millimetre wide receives only about 377 X-ray photons. Go to a much lower dose and you have around ten photons per pixel.

Now think about where in the film those ten photons are absorbed. On average eight stop in the top half and two in the bottom half. But that is only the average. In one particular pixel it might be six and four.

If the film collects charge equally well at every depth, this does not matter: ten photons give the same signal wherever they land. The formula in the box says this. The signal is the number of photons absorbed at each depth, P of x, multiplied by the fraction of charge collected from that depth, eta of x, added up over the thickness. If eta is constant, the depth distribution drops out.

## Slide 5. Depth non-uniformity turns statistics into noise

If eta is not constant, it does not drop out.

Suppose the bottom of the film is worse than the top, with more traps and a shorter carrier lifetime. Then a photon absorbed near the bottom gives less signal than one absorbed near the top. Two pixels that receive exactly the same number of photons now give different signals, purely because of where the photons happened to stop.

So a random effect that should average away is turned into pixel-to-pixel noise. The plot on the left shows the signal across a conventional perovskite array, and next to it the image that results. The authors' simulation gives a spread of about seven hundred thousand electrons, which matches what they measure on conventionally made films.

One practical point: this does not show up when you test a single pixel with a laboratory electrometer, which is how many record results in this field have been measured. You only see it in a real array.

## Slide 6. The gradient comes from hotplate annealing

Why would a film be worse at the bottom than at the top? The authors trace it to the annealing step.

Normally the wet film is put on a hotplate. Heat comes in from below, and the solvent and the volatile organic components leave from the top surface into the air. So during crystallisation there are three phases present, solid, liquid and gas, and both a temperature gradient and a composition gradient through the film. Their thermal simulation gives a difference of 1.7 degrees between the top and bottom of a 500 micrometre film.

That sounds small, but the consequences are measurable. They find lead iodide left at the surface, residual solvent trapped inside, and a carrier lifetime that changes through the thickness.

## Slide 7. The fix: grow and anneal entirely in liquid

The fix is to take the gas phase away.

The film is grown from solution by chemical bath deposition, and then, instead of going on a hotplate, it is annealed while immersed in a hot oil. The oil is anisole, at 80 to 120 degrees. The authors call the whole route liquid-phase growth and annealing.

The oil does two jobs. It heats the film from all sides, so the simulated gradient falls from 1.7 degrees to 0.4. And it mixes with the solvent that is leaving the film, so the solvent is carried away without the surface ever drying out in air.

The table has one number that matters for manufacturing. In their recipe the hotplate anneal took eight hours and the oil anneal took thirty minutes. Everything is done in ambient air, because the liquid keeps water and oxygen away from the film.

## Slide 8. Carrier lifetime is now the same at every depth

Does it work? These maps show carrier lifetime measured on a cross-section of the film, so the vertical direction in each map is depth.

On the left is the film annealed in liquid: the lifetime is even over the whole cross-section. On the right is the hotplate film. It is fairly even from side to side, but it changes strongly from top to bottom. Note that the colour scales are different. The left one runs from 250 to 350 nanoseconds and the right one from 50 to 150.

The table has the supporting numbers. Lifetime goes up from 50 to 150 nanoseconds to 300 to 350. The mobility-lifetime product, which sets how far charge travels before it is lost, triples. The activation energy for ion movement rises from 0.26 to 0.42 electronvolts, which means the ions are harder to move, and the response gets faster.

## Slide 9. Array-level noise falls by more than ten times

Now the device result. They put the film on a 64 by 64 pixel array with a 200 micrometre pitch.

The chart compares image noise in electrons, on a log scale. At the top is their own hotplate film at about 751 thousand. At the bottom is the liquid-annealed film at about 62 thousand. That is twelve times lower. In between are published perovskite panels and amorphous selenium at 98 thousand, so this is the first perovskite array in this comparison that is quieter than selenium.

The uniformity numbers move the same way. Photo-response non-uniformity falls from eight percent to 0.68 percent. Dark-signal non-uniformity falls from 5,400 electrons to about 630. The noise-equivalent dose is 203 picogray, which corresponds to about thirty X-ray photons. And resolution is 2.75 line pairs per millimetre, which is close to the limit for this pixel size.

## Slide 10. High quantum efficiency at a far lower pixel dose

The figure of merit for an X-ray imager is detective quantum efficiency, or DQE. It tells you how much of the information in the X-ray beam ends up in the image.

The chart plots DQE against dose. The grey points are commercial and published detectors as quoted in the paper: between 38 and 75 percent, at doses from about two microgray up to several hundred. The red point is this work: 71.6 percent at 40.6 nanogray. So the efficiency is in the same range as the best, at a dose more than fifty times lower than the nearest comparison point.

Two cautions, which the footnotes carry. The comparison points come from other papers measured under other conditions. And the red point is a per-pixel dose, which I will explain on slide 12.

On the right are images of a molar at three doses. At 25.9 nanogray per pixel you can still see the pulp cavity and the dentin. The last panel is a commercial dental unit at 18.2 microgray, and the authors point out that it loses detail in the root.

## Slide 11. What it could replace, and why

So what would this displace, and why would anyone switch?

Against scintillator panels, the argument is the one for any direct detector: no light spread, so a sharper image at the same pixel size, a simpler stack without a needle-crystal scintillator, and more signal per absorbed photon.

Against amorphous selenium, the argument is that the perovskite works at general radiography energies, was tested at twenty volts or less, and now has lower noise at array level.

Against earlier perovskite panels, the argument is the most practical one. The materials and backplanes are the same. What changes is one process step, and that step is shorter and runs in ambient air. That is a small thing for a manufacturer to adopt.

The box at the bottom is where the demand would come from: imaging where the patient gets many exposures or is especially sensitive. The authors name digital subtraction angiography, paediatric and prenatal CT, and dental imaging. They also suggest the same physics matters for photon-counting and particle detectors.

## Slide 12. What still stands in the way

Now the problems, and the first is the most important.

The 40.6 nanogray is a per-pixel integration dose. The diagram shows why that differs from patient dose. The prototype reads the array one row at a time while the X-ray source stays on for the whole frame. Each row only integrates for one sixty-fourth of the frame, so each pixel sees a tiny dose. But the object is exposed the whole time, and the authors state that the dose for a full frame was 2.60 microgray, which is in the same range as today's panels. To turn the detector's sensitivity into a real saving for the patient, you need a backplane where every pixel integrates at once and stores its charge, with a short X-ray pulse. That backplane was not built here.

Second, scale. The array is 12.8 millimetres square. The larger images, including the bat on the title slide, were stitched from up to 55 frames by moving the object.

Third, stability. It is shown for about 46 minutes of X-ray switching and an hour of dark current, on unencapsulated devices. There is no data on lag, ghosting or radiation hardness, which matter for video-rate imaging.

Fourth, the film contains lead, and the European exemption that allows lead in X-ray detectors is under review.

Finally, this is one group's result, and they are not alone in the field. At least one company already offers perovskite panels for evaluation.

So my reading is that the physics result is convincing and the process change is cheap. Whether it replaces anything depends on a readout that has not been demonstrated, and on lifetime data that does not exist yet.

## Slide 13. Sources

These are the sources. The paper and its supplementary file are open access under a Creative Commons licence, which is why the figures can be reproduced here with credit. The two charts, the detector schematics and the timing diagram were drawn for this talk.

One thing to be clear about: the comparison numbers for other detectors are quoted from the paper, which takes them from the references listed. They were not checked against those references for this talk.

---

## Notes for the presenter

- **Units.** Dose is in gray in air. 1 µGy = 1,000 nGy = 1,000,000 pGy. The paper writes this as Gy with a subscript "air".
- **DQE.** Detective quantum efficiency at zero spatial frequency. 100 % would be an ideal detector limited only by photon statistics.
- **PRNU and DSNU.** Photo-response non-uniformity and dark-signal non-uniformity: the pixel-to-pixel spread under illumination and in the dark.
- **Likely question: "Is 40.6 nGy the patient dose?"** No. See slide 12. The authors say so themselves and give 2.60 µGy for the full frame.
- **Likely question: "Why not just use a thinner film?"** A thinner film absorbs fewer X-rays. The authors calculate detection efficiency peaking at 89.7 % for 500 µm; thinner films lose absorption and thicker ones lose charge collection.
- **Likely question: "What is the film made of?"** A mixed formamidinium and methylammonium lead iodide perovskite, grown on a thin seed layer.
- **What was not verified.** Figures for other detectors (dose per frame, DQE, noise) are as quoted in the paper. The statement that a company offers perovskite panels for evaluation, and the status of the lead exemption, come from an earlier review in this project (`findings/perovskite-direct-xray-fpd/`), not from this paper.
