#!/usr/bin/env python3
"""Build the standalone MCMC Companion Guide PDF (not derived from the notebook)."""

from pathlib import Path

from fpdf import FPDF

OUTPUT = Path(__file__).resolve().parent / "MCMC_Companion_Guide.pdf"


class GuidePDF(FPDF):
    def header(self):
        if self.page_no() > 1:
            self.set_font("Helvetica", "I", 9)
            self.set_text_color(100, 100, 100)
            self.cell(0, 8, "MCMC Companion Guide", align="R", new_x="LMARGIN", new_y="NEXT")
            self.ln(2)

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 9)
        self.set_text_color(120, 120, 120)
        self.cell(0, 10, f"Page {self.page_no()}", align="C")

    def chapter_title(self, title: str):
        self.set_font("Helvetica", "B", 16)
        self.set_text_color(20, 60, 100)
        self.multi_cell(0, 10, title, new_x="LMARGIN", new_y="NEXT")
        self.ln(2)
        self.set_text_color(0, 0, 0)

    def body(self, text: str):
        self.set_font("Helvetica", "", 11)
        self.multi_cell(0, 6, text, new_x="LMARGIN", new_y="NEXT")
        self.ln(2)

    def bullet(self, text: str):
        self.set_font("Helvetica", "", 11)
        self.multi_cell(0, 6, f"- {text}", new_x="LMARGIN", new_y="NEXT")

    def formula_block(self, text: str):
        self.set_font("Courier", "", 10)
        self.set_fill_color(245, 245, 245)
        self.multi_cell(0, 5, text, fill=True, new_x="LMARGIN", new_y="NEXT")
        self.ln(3)
        self.set_font("Helvetica", "", 11)


def build():
    pdf = GuidePDF()
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.add_page()

    # Title page
    pdf.set_font("Helvetica", "B", 24)
    pdf.ln(40)
    pdf.cell(0, 12, "Markov Chain Monte Carlo", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 14)
    pdf.cell(0, 10, "A Companion Guide to Concepts and Practice", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(20)
    pdf.set_font("Helvetica", "I", 11)
    pdf.multi_cell(
        0,
        6,
        "This document is written to be read independently of the project Jupyter "
        "notebook. It emphasizes motivation, theory, design choices, and pitfalls "
        "rather than executable code.",
        align="C",
    )

    sections = [
        (
            "1. Why Monte Carlo, and Why Markov Chains?",
            [
                "Many scientific questions reduce to expectations under a probability "
                "distribution: the posterior mean of a parameter, the probability that "
                "a model exceeds a threshold, or the predictive distribution of future "
                "data. When the distribution is known only up to a normalizing constant "
                "pi(theta) proportional to f(theta), direct sampling is often impossible.",
                "Classical Monte Carlo draws independent samples theta^(1), ..., "
                "theta^(N) from pi and approximates E[g(theta)] by (1/N) sum g(theta^(i)). "
                "Independent sampling requires either a closed-form sampler or a method "
                "like rejection or importance sampling that remains efficient in the "
                "dimension of theta.",
                "Markov Chain Monte Carlo replaces independence with dependence: "
                "samples form a Markov chain whose stationary distribution is pi. "
                "Correlated samples still yield consistent estimates if the chain is "
                "ergodic and enough iterations are used. The trade-off is bias from "
                "finite length and autocorrelation against the flexibility to explore "
                "high-dimensional, multimodal posteriors.",
            ],
        ),
        (
            "2. Markov Chains: Definitions That Matter",
            [
                "A discrete-time Markov chain {X_t} satisfies P(X_{t+1} | X_t, X_{t-1}, ...) "
                "= P(X_{t+1} | X_t). The transition kernel K(x, dy) describes how the "
                "chain moves from state x. For continuous state spaces, integrals replace sums.",
                "A distribution pi is stationary if, when X_t ~ pi, then X_{t+1} ~ pi. "
                "Equivalently, pi(y) = integral pi(x) K(x, y) dx. MCMC constructs K so "
                "that pi is the target posterior (or likelihood times prior).",
                "Ergodicity (informally): the chain forgets its initial state and time "
                "averages converge to expectations under pi. Practically, you need "
                "aperiodicity, irreducibility on the support of pi, and often Harris "
                "recurrence for rigorous guarantees. In applied work, poor mixing can "
                "violate these intuitions even when theory holds on paper.",
            ],
        ),
        (
            "3. Detailed Balance and Reversibility",
            [
                "A sufficient condition for stationarity is detailed balance:",
            ],
        ),
    ]

    pdf.add_page()
    for title, paragraphs in sections[:3]:
        pdf.chapter_title(title)
        for p in paragraphs:
            pdf.body(p)
    pdf.formula_block("pi(x) K(x, y) = pi(y) K(y, x)   for all x, y")
    pdf.body(
        "Reversible chains are easier to analyze and diagnose. Metropolis-Hastings "
        "and Gibbs updates are typically constructed so that each step satisfies "
        "detailed balance with respect to pi, hence the full chain has pi as a "
        "stationary distribution."
    )

    pdf.chapter_title("4. Metropolis-Hastings in Words")
    pdf.body(
        "Given current state x, propose y ~ q(y | x). Accept with probability "
        "alpha = min(1, r) where r compares target densities and proposal asymmetry:"
    )
    pdf.formula_block(
        "r = [ pi(y) q(x | y) ] / [ pi(x) q(y | x) ]\n"
        "(Use only ratios; omit constants shared by pi and pi.)"
    )
    pdf.body(
        "If y is rejected, set X_{t+1} = x. The accept/reject step compensates for "
        "proposal bias. Random-walk proposals q(y|x) = q(y-x) are common: easy to "
        "implement but sensitive to step size. Too small: slow exploration; too "
        "large: high rejection and sticky chains."
    )

    pdf.chapter_title("5. Gibbs Sampling")
    pdf.body(
        "When the full conditional distributions pi(theta_j | theta_{-j}) are "
        "tractable, Gibbs sampling cycles through coordinates, replacing each "
        "theta_j with a draw from its conditional while holding others fixed. Each "
        "univariate update is a valid Metropolis step with acceptance probability 1."
    )
    pdf.bullet("Advantage: no tuning of acceptance for individual conditionals.")
    pdf.bullet(
        "Risk: strong posterior dependence between blocks causes slow movement; "
        "reparameterization or joint blocks may be necessary."
    )
    pdf.bullet(
        "Data augmentation: introduce auxiliary variables so conditionals become "
        "simple (e.g., mixture indicators, latent ranks)."
    )

    pdf.chapter_title("6. Convergence, Burn-In, and Effective Sample Size")
    pdf.body(
        "The chain starts at X_0, which is usually not drawn from pi. Early "
        "iterations (burn-in / warmup) are discarded. There is no universal rule "
        "for burn-in length: use trace plots, running means, and comparisons of "
        "multiple chains started at overdispersed points."
    )
    pdf.body(
        "Autocorrelation reduces information per iteration. Effective sample size "
        "(ESS) estimates how many independent draws would carry similar precision. "
        "Thinning (keeping every k-th sample) does not increase ESS per compute for "
        "fixed target precision; it mainly saves storage. Prefer running longer "
        "chains or better algorithms over aggressive thinning."
    )

    pdf.chapter_title("7. Diagnostics You Should Not Skip")
    pdf.bullet("Trace plots: fuzzy caterpillars, not trends or stuck periods.")
    pdf.bullet("Running quantiles: stability across the retained sample.")
    pdf.bullet("Gelman-Rubin R-hat: compare within- and between-chain variance (R-hat near 1).")
    pdf.bullet("Posterior predictive checks: does the model generate data like what you observed?")
    pdf.body(
        "Failure modes include multimodality (chains stuck in different modes), "
        "label switching in mixture models, Neal's funnel in hierarchical models, "
        "and ridges when parameters are weakly identified."
    )

    pdf.chapter_title("8. When MCMC Is - and Is Not - the Right Tool")
    pdf.body(
        "Prefer variational inference, Laplace approximations, or analytic conjugate "
        "updates when they meet accuracy needs with less tuning. Use specialized "
        "samplers (HMC, NUTS) when gradients are available and dimension is moderate "
        "to high. Use MCMC when the posterior is messy but evaluating pi(theta) (or "
        "its log) is feasible."
    )
    pdf.bullet("Hamiltonian Monte Carlo: uses gradient information for distant proposals.")
    pdf.bullet("Parallel tempering: swaps between heated chains to cross barriers.")
    pdf.bullet("Sequential Monte Carlo: particle filters for sequential learning.")

    pdf.chapter_title("9. Relationship to the Project Notebook")
    pdf.body(
        "The notebook mcmc_tutorial.ipynb implements discrete Markov chains, "
        "Metropolis random walks, Gibbs steps, diagnostic plots, and a complete "
        "Bayesian logistic regression example. Read this guide for narrative and "
        "design context; use the notebook to build intuition through computation. "
        "The two resources overlap in topic but not in structure: this PDF does not "
        "reproduce cell-by-cell notebook content."
    )

    pdf.chapter_title("10. Further Reading")
    pdf.bullet("Brooks, Gelman, Jones & Meng (eds.), Handbook of Markov Chain Monte Carlo.")
    pdf.bullet("Robert & Casella, Monte Carlo Statistical Methods.")
    pdf.bullet("Gelman et al., Bayesian Data Analysis (MCMC chapters).")
    pdf.bullet("Hoffman & Gelman, The No-U-Turn Sampler (NUTS), JMLR 2014.")

    pdf.output(OUTPUT)
    print(f"Wrote {OUTPUT}")


if __name__ == "__main__":
    build()
