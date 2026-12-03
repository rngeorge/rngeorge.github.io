# Example Note: The Gravitational-Wave Chirp

*Placeholder note showing math, an image, and a citation. Replace or delete this file (`content/notes/2026-12-03-example-note.md`).*

As two compact objects spiral toward each other, the gravitational-wave frequency $f$ rises over time. To leading order, its rate of change depends on a single combination of the component masses $m_1$ and $m_2$, the **chirp mass**:

$$
\mathcal{M} = \frac{(m_1 m_2)^{3/5}}{(m_1 + m_2)^{1/5}}.
$$

The frequency evolves as

$$
\frac{df}{dt} = \frac{96}{5}\,\pi^{8/3}\left(\frac{G\mathcal{M}}{c^3}\right)^{5/3} f^{11/3},
$$

so measuring $f$ and $\dot f$ gives a direct estimate of $\mathcal{M}$. This was the first quantity extracted from GW150914 [^ligo2016].

## Figure

![Illustrative chirp: an oscillation whose frequency and amplitude increase toward merger](../assets/notes/example-chirp.svg)

*Figure 1. Illustrative chirp waveform (not real data): frequency and amplitude grow toward merger.*

## References

[^ligo2016]: B. P. Abbott et al. (LIGO Scientific Collaboration and Virgo Collaboration), "Observation of Gravitational Waves from a Binary Black Hole Merger," *Phys. Rev. Lett.* **116**, 061102 (2016). [doi:10.1103/PhysRevLett.116.061102](https://doi.org/10.1103/PhysRevLett.116.061102)
