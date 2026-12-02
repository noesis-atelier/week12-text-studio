(function (root, factory) {
  "use strict";
  const api = factory();
  if (typeof module === "object" && module && module.exports) {
    module.exports = api;
  } else if (root) {
    root.Week12Core = api;
  }
})(typeof globalThis !== "undefined" ? globalThis : this, function () {
  "use strict";

  const DEFAULT_PUNCT_REGEX = /[-_:;.,!?()]/g;
  const ORDER2_SEP = "\u0000";

  function makeSeededRng(seed) {
    let state = (Number.isFinite(Number(seed)) ? Number(seed) : 20) >>> 0;
    return function nextFloat() {
      state = (state + 0x6d2b79f5) >>> 0;
      let t = Math.imul(state ^ (state >>> 15), 1 | state);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  function setProp(obj, key, value) {
    Object.defineProperty(obj, key, {
      value,
      enumerable: true,
      writable: true,
      configurable: true,
    });
  }

  function tokenize(text, options) {
    if (typeof text !== "string" || text.length === 0) {
      return [];
    }
    const opts = options || {};
    const punctRe = opts.regex instanceof RegExp ? opts.regex : DEFAULT_PUNCT_REGEX;
    const rawTokens = text.trim().split(/\s+/);
    const tokens = [];
    for (let i = 0; i < rawTokens.length; i += 1) {
      const cleaned = rawTokens[i].replace(punctRe, "").toLowerCase().trim();
      if (cleaned.length > 0) {
        tokens.push(cleaned);
      }
    }
    return tokens;
  }

  function countWords(input, options) {
    const tokens = Array.isArray(input) ? input : tokenize(input, options);
    const counts = {};
    for (let i = 0; i < tokens.length; i += 1) {
      const tok = String(tokens[i]);
      if (!tok) continue;
      const prev = Object.hasOwn(counts, tok) ? counts[tok] : 0;
      setProp(counts, tok, prev + 1);
    }
    return counts;
  }

  function sortedWordFrequencies(input, options) {
    const counts = input && !Array.isArray(input) && typeof input === "object" ? input : countWords(input, options);
    return Object.keys(counts)
      .map((word) => ({ word, count: counts[word] }))
      .sort((a, b) => b.count - a.count || a.word.localeCompare(b.word));
  }

  function buildMarkovChain(input, options) {
    const opts = options || {};
    const order = opts.order === 2 ? 2 : 1;
    const tokens = Array.isArray(input) ? input.slice() : tokenize(input, opts);
    const transitions = {};

    if (tokens.length === 0) {
      return { order, tokens: [], transitions, states: [] };
    }

    if (order === 1) {
      for (let i = 0; i < tokens.length; i += 1) {
        const cur = tokens[i];
        const nxt = tokens[(i + 1) % tokens.length];
        if (!Object.hasOwn(transitions, cur)) {
          setProp(transitions, cur, []);
        }
        transitions[cur].push(nxt);
      }
    } else if (tokens.length === 1) {
      const key = `${tokens[0]}${ORDER2_SEP}${tokens[0]}`;
      setProp(transitions, key, [tokens[0]]);
    } else {
      for (let i = 0; i < tokens.length; i += 1) {
        const w1 = tokens[i];
        const w2 = tokens[(i + 1) % tokens.length];
        const nxt = tokens[(i + 2) % tokens.length];
        const key = `${w1}${ORDER2_SEP}${w2}`;
        if (!Object.hasOwn(transitions, key)) {
          setProp(transitions, key, []);
        }
        transitions[key].push(nxt);
      }
    }

    return {
      order,
      tokens,
      transitions,
      states: Object.keys(transitions),
    };
  }

  function generateMarkov(chain, options) {
    if (!chain || !Array.isArray(chain.tokens) || chain.tokens.length === 0) {
      return [];
    }
    const opts = options || {};
    const length = Number.isFinite(opts.length) ? Math.min(10000, Math.max(0, Math.floor(opts.length))) : 16;
    if (length === 0) {
      return [];
    }
    const rng = makeSeededRng(opts.seed !== undefined ? opts.seed : 20);
    const tokens = chain.tokens;
    const transitions = chain.transitions || {};
    const order = chain.order === 2 ? 2 : 1;

    if (order === 1 || tokens.length === 1) {
      let current =
        typeof opts.startWord === "string" && Object.hasOwn(transitions, opts.startWord)
          ? opts.startWord
          : tokens[Math.floor(rng() * tokens.length)];
      const output = [current];
      while (output.length < length) {
        const candidates = Object.hasOwn(transitions, current) ? transitions[current] : tokens;
        current = candidates[Math.floor(rng() * candidates.length)];
        output.push(current);
      }
      return output;
    }

    const startIdx = Math.floor(rng() * tokens.length);
    let w1 = tokens[startIdx];
    let w2 = tokens[(startIdx + 1) % tokens.length];
    if (typeof opts.startWord === "string") {
      const idx = tokens.indexOf(opts.startWord);
      if (idx >= 0) {
        w1 = tokens[idx];
        w2 = tokens[(idx + 1) % tokens.length];
      }
    }
    const output = length === 1 ? [w1] : [w1, w2];
    while (output.length < length) {
      const key = `${w1}${ORDER2_SEP}${w2}`;
      const candidates = Object.hasOwn(transitions, key) ? transitions[key] : tokens;
      const nxt = candidates[Math.floor(rng() * candidates.length)];
      output.push(nxt);
      w1 = w2;
      w2 = nxt;
    }
    return output;
  }

  function scrambleWords(input, options) {
    const tokens = Array.isArray(input) ? input : tokenize(input, options);
    if (tokens.length === 0) return [];
    const opts = options || {};
    const length = Number.isFinite(opts.length)
      ? Math.min(10000, Math.max(0, Math.floor(opts.length)))
      : Math.min(20, tokens.length);
    const rng = makeSeededRng(opts.seed !== undefined ? opts.seed : 20);
    const out = [];
    for (let i = 0; i < length; i += 1) {
      out.push(tokens[Math.floor(rng() * tokens.length)]);
    }
    return out;
  }

  function softmax(logits) {
    const maxVal = Math.max.apply(null, logits);
    const exps = logits.map((v) => Math.exp(v - maxVal));
    const total = exps.reduce((a, b) => a + b, 0) || 1;
    return exps.map((v) => v / total);
  }

  function roleForToken(tok, idx, tokens) {
    const dets = new Set(["a", "an", "the"]);
    const verbs = new Set(["bit", "bite", "bites", "chased", "saw", "fed"]);
    if (dets.has(tok)) return "det";
    if (verbs.has(tok)) return "verb";
    const verbIdx = tokens.findIndex((t) => verbs.has(t));
    if (verbIdx !== -1 && idx < verbIdx) return "agent";
    if (verbIdx !== -1 && idx > verbIdx) return "patient";
    return "noun";
  }

  function computeToyAttention(sentence) {
    const tokens = tokenize(sentence);
    const dk = 4;
    const scale = Math.sqrt(dk);

    // 4D interpretable Q/K embeddings capturing syntactic role + position:
    // dims: [verb-query, agent-slot, patient-slot, function-word]
    const queries = tokens.map((tok, idx) => {
      const role = roleForToken(tok, idx, tokens);
      if (role === "verb") return [0.6, 2.2, 1.5, -1.0];
      if (role === "agent") return [2.0, 0.8, 0.3, -0.5];
      if (role === "patient") return [1.6, 0.3, 0.9, -0.5];
      return [0.1, 0.4, 0.4, 1.6];
    });

    const keys = tokens.map((tok, idx) => {
      const role = roleForToken(tok, idx, tokens);
      if (role === "verb") return [2.1, 0.5, 0.5, -0.8];
      if (role === "agent") return [0.7, 2.3, 0.2, -0.6];
      if (role === "patient") return [0.6, 0.2, 2.1, -0.6];
      return [-0.4, 0.1, 0.1, 1.7];
    });

    const rawScores = queries.map((q) =>
      keys.map((k) => {
        let dot = 0;
        for (let d = 0; d < dk; d += 1) {
          dot += q[d] * k[d];
        }
        return dot / scale;
      })
    );

    const weights = rawScores.map((row) => softmax(row));
    const verbIdx = tokens.findIndex((t) => roleForToken(t, tokens.indexOf(t), tokens) === "verb");
    let agentOfBit = null;
    let patientOfBit = null;
    if (verbIdx >= 0) {
      const verbRow = weights[verbIdx];
      let bestAgentScore = -1;
      let bestPatientScore = -1;
      for (let j = 0; j < tokens.length; j += 1) {
        const role = roleForToken(tokens[j], j, tokens);
        if (role === "agent" && verbRow[j] > bestAgentScore) {
          bestAgentScore = verbRow[j];
          agentOfBit = tokens[j];
        }
        if (role === "patient" && verbRow[j] > bestPatientScore) {
          bestPatientScore = verbRow[j];
          patientOfBit = tokens[j];
        }
      }
    }

    return {
      tokens,
      dk,
      rawScores,
      weights,
      agentOfBit,
      patientOfBit,
    };
  }

  const BPE_SPECIAL_SPLITS = {
    strawberry: [3, 2, 5],
    strawberries: [3, 2, 4, 3],
    understanding: [5, 5, 3],
    transformer: [5, 4, 2],
    transformers: [5, 4, 3],
    tokenization: [5, 2, 5],
    tokenizer: [5, 2, 2],
    attention: [2, 3, 4],
    embeddings: [2, 3, 5],
    embedding: [2, 3, 4],
    hallucination: [4, 2, 2, 5],
    intelligence: [2, 4, 6],
    deconstruct: [2, 3, 6],
  };

  const BPE_PREFIXES = [
    "under",
    "super",
    "inter",
    "trans",
    "over",
    "anti",
    "auto",
    "post",
    "pre",
    "sub",
    "dis",
    "mis",
    "non",
    "de",
    "re",
    "un",
    "im",
    "in",
  ];

  const BPE_SUFFIXES = [
    "ational",
    "ization",
    "ation",
    "ition",
    "ments",
    "ment",
    "ness",
    "less",
    "able",
    "ible",
    "ance",
    "ence",
    "ings",
    "ing",
    "ers",
    "est",
    "ies",
    "ied",
    "tion",
    "sion",
    "ity",
    "ize",
    "ise",
    "ful",
    "ous",
    "er",
    "ed",
    "ly",
    "al",
  ];

  const BPE_FIXED_IDS = {
    str: 496,
    aw: 675,
    berry: 19772,
    under: 5032,
    stand: 2811,
    ing: 278,
    trans: 2909,
    form: 689,
    er: 263,
    ers: 388,
  };

  function sliceByLengths(word, lengths) {
    const parts = [];
    let offset = 0;
    for (let i = 0; i < lengths.length; i += 1) {
      const len = lengths[i];
      if (offset >= word.length) break;
      parts.push(word.slice(offset, offset + len));
      offset += len;
    }
    if (offset < word.length) {
      parts.push(word.slice(offset));
    }
    return parts.filter(Boolean);
  }

  function splitWordBpe(word) {
    if (!word) return [];
    const lower = word.toLowerCase();
    if (Object.hasOwn(BPE_SPECIAL_SPLITS, lower)) {
      return sliceByLengths(word, BPE_SPECIAL_SPLITS[lower]);
    }
    if (word.length <= 4) {
      return [word];
    }

    let remaining = word;
    const prefixTokens = [];
    const suffixTokens = [];

    for (let i = 0; i < BPE_PREFIXES.length; i += 1) {
      const p = BPE_PREFIXES[i];
      if (remaining.length - p.length >= 3 && remaining.toLowerCase().startsWith(p)) {
        prefixTokens.push(remaining.slice(0, p.length));
        remaining = remaining.slice(p.length);
        break;
      }
    }

    for (let i = 0; i < BPE_SUFFIXES.length; i += 1) {
      const s = BPE_SUFFIXES[i];
      if (remaining.length - s.length >= 3 && remaining.toLowerCase().endsWith(s)) {
        suffixTokens.unshift(remaining.slice(remaining.length - s.length));
        remaining = remaining.slice(0, remaining.length - s.length);
        break;
      }
    }

    if (suffixTokens.length === 0 && remaining.length > 4 && remaining.toLowerCase().endsWith("s")) {
      suffixTokens.unshift(remaining.slice(-1));
      remaining = remaining.slice(0, -1);
    }

    const stemTokens = [];
    if (remaining.length <= 5) {
      if (remaining) stemTokens.push(remaining);
    } else {
      for (let idx = 0; idx < remaining.length; idx += 3) {
        stemTokens.push(remaining.slice(idx, idx + 3));
      }
    }

    return prefixTokens.concat(stemTokens, suffixTokens);
  }

  function deterministicTokenId(token) {
    const key = String(token).toLowerCase();
    if (Object.hasOwn(BPE_FIXED_IDS, key)) {
      return BPE_FIXED_IDS[key];
    }
    let hash = 2166136261;
    for (let i = 0; i < token.length; i += 1) {
      hash ^= token.charCodeAt(i);
      hash = Math.imul(hash, 16777619) >>> 0;
    }
    return 1000 + (hash % 49000);
  }

  function bpeToyTokenize(text) {
    if (typeof text !== "string") {
      return { tokens: [], ids: [], charCount: 0, tokenCount: 0 };
    }
    const charCount = text.length;
    const trimmed = text.trim();
    if (!trimmed) {
      return { tokens: [], ids: [], charCount, tokenCount: 0 };
    }

    const chunks = trimmed.split(/\s+/);
    const tokens = [];
    for (let i = 0; i < chunks.length; i += 1) {
      const chunk = chunks[i];
      const match = /^([^A-Za-z0-9]*)([A-Za-z0-9']+)([^A-Za-z0-9]*)$/.exec(chunk);
      if (!match) {
        tokens.push(chunk);
        continue;
      }
      const leadPunct = match[1];
      const coreWord = match[2];
      const trailPunct = match[3];
      if (leadPunct) tokens.push(leadPunct);
      const subwords = splitWordBpe(coreWord);
      for (let j = 0; j < subwords.length; j += 1) {
        tokens.push(subwords[j]);
      }
      if (trailPunct) tokens.push(trailPunct);
    }

    const ids = tokens.map(deterministicTokenId);
    return {
      tokens,
      ids,
      charCount,
      tokenCount: tokens.length,
    };
  }

  function computeSyntaxAttention(sentence) {
    const base = computeToyAttention(typeof sentence === "string" ? sentence : "");
    const tokens = base.tokens;
    const verbIndex = tokens.findIndex((tok, idx) => roleForToken(tok, idx, tokens) === "verb");
    const verbToken = verbIndex >= 0 ? tokens[verbIndex] : null;
    const verbWeights = verbIndex >= 0 ? base.weights[verbIndex].slice() : [];

    let subject = null;
    let object = null;
    const focusWeights = tokens.map((tok, idx) => {
      const rawRole = roleForToken(tok, idx, tokens);
      const role = rawRole === "agent" ? "subject" : rawRole === "patient" ? "object" : rawRole;
      const weight = verbWeights[idx] || 0;
      const entry = { token: tok, index: idx, role, weight };
      if (role === "subject" && (!subject || weight > subject.weight)) {
        subject = entry;
      }
      if (role === "object" && (!object || weight > object.weight)) {
        object = entry;
      }
      return entry;
    });

    return {
      tokens,
      dk: base.dk,
      weights: base.weights,
      verbIndex,
      verbToken,
      verbWeights,
      focusWeights,
      subject,
      object,
      subjectWeight: subject ? subject.weight : 0,
      objectWeight: object ? object.weight : 0,
      agentOfBit: base.agentOfBit,
      patientOfBit: base.patientOfBit,
    };
  }

  function simulateCueScrub(scrubPercent) {
    const num = Number(scrubPercent);
    const clamped = Number.isFinite(num) ? Math.min(100, Math.max(0, num)) : 0;
    const ratio = clamped / 100;
    const bertScore = Math.round((77 - 24 * ratio) * 10) / 10;
    const humanScore = 80;
    const randomBaseline = 50;
    const cueOnlyBaseline = Math.round((61 - 11 * ratio) * 10) / 10;
    const cueIntactPercent = Math.round((100 - clamped) * 10) / 10;

    return {
      scrubPercent: Math.round(clamped * 10) / 10,
      cueIntactPercent,
      bertScore,
      humanScore,
      randomBaseline,
      cueOnlyBaseline,
      gapToHuman: Math.round((humanScore - bertScore) * 10) / 10,
    };
  }

  return {
    DEFAULT_PUNCT_REGEX,
    ORDER2_SEP,
    tokenize,
    splitAndClean: tokenize,
    normalizeTokens: tokenize,
    countWords,
    wordCounts: countWords,
    sortedWordFrequencies,
    buildMarkovChain,
    buildMarkov: buildMarkovChain,
    createMarkovModel: buildMarkovChain,
    generateMarkov,
    sampleMarkov: generateMarkov,
    walkMarkov: generateMarkov,
    scrambleWords,
    computeToyAttention,
    bpeToyTokenize,
    computeSyntaxAttention,
    simulateCueScrub,
  };
});
