# Prisma Shelf Guide

**Domain:** Computer science, human–computer interaction, UX/UI design  
**Tools:** Figma, paper prototyping, usability evaluation, UEQ-S  
**Context:** Individual university coursework, University of Oulu, 2026

> An independent concept prototype inspired by shopping in Finland. Not affiliated with Prisma or S Group.

## Problem

New residents and tourists can struggle to locate products in large Finnish supermarkets and understand Finnish or Swedish product labels. My own shopping experience inspired a concept that links product discovery to navigation and label understanding.

## Solution

I designed a multilingual mobile shopping flow that combines:

- Product search and product details
- Branch-level stock availability and last-update time
- Aisle, shelf and section information with a simplified route map
- An illustrative label-scanning and translation experience, with the original text and uncertainty warnings

## Design and evaluation

I created a persona and journey map, built a 12-screen paper prototype, and evaluated three shopping tasks with four international students. Feedback informed the high-fidelity Figma prototype:

| Observed issue or suggestion | Design response |
| --- | --- |
| Extra navigation from stock information to shelf details | Direct Find Shelf action |
| Map start and destination were unclear | More visible route markers and directions |
| Translation accuracy was uncertain | Original Finnish text alongside translation warnings |
| Stock information can become outdated | More prominent update timestamps |

Six respondents subsequently completed the UEQ-S questionnaire. Reported ratings were 2.96 pragmatic quality, 2.71 hedonic quality and 2.83 overall, on the −3 to +3 scale. This small-sample questionnaire is encouraging but does not demonstrate a measured real-world improvement.

## Status and future work

The Figma prototype represents the proposed interaction, not a deployed product. Stock and shelf data are illustrative; real-time inventory, OCR, translation and indoor navigation are not implemented. Future work would validate task completion, time and error rates in an actual store, with permission and accurate product data. For safety-critical dietary information, original labels and uncertainty must remain visible.

This project demonstrates user-centered software design, prototyping, iterative evaluation and consideration of AI-assisted features.
