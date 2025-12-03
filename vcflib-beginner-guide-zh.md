# vcflib 生物信息学初学者完全指南

## 目录

- [简介](#简介)
- [VCF格式基础](#vcf格式基础)
- [安装vcflib](#安装vcflib)
- [工具分类概览](#工具分类概览)
- [常用工具详解](#常用工具详解)
- [实战案例](#实战案例)
- [最佳实践](#最佳实践)
- [参考资源](#参考资源)

---

## 简介

### 什么是vcflib？

**vcflib** 是一个强大的C++库和命令行工具集，专门用于解析、操作和分析VCF（Variant Call Format，变异调用格式）文件。它是生物信息学领域处理基因组变异数据的核心工具之一。

### 核心特点

- ✅ **高性能**：使用C++编写，处理大规模VCF文件效率高
- ✅ **丰富的工具集**：包含70+个专用工具，覆盖过滤、转换、统计等各种场景
- ✅ **流式处理**：支持Unix管道，可以高效组合多个工具
- ✅ **API友好**：提供C++ API和Python绑定
- ✅ **活跃维护**：被广泛应用于人类泛基因组参考联盟(HPRC)等重要项目

### 适用人群

- 基因组学研究人员
- 生物信息学分析师
- 变异检测和注释工作者
- 群体遗传学研究者

---

## VCF格式基础

### VCF是什么？

VCF（Variant Call Format）是一种文本格式，用于存储基因组序列变异信息。它是基因组变异检测的标准输出格式。

### VCF文件结构

一个典型的VCF文件包含以下部分：

```
##fileformat=VCFv4.2
##reference=hg38
##INFO=<ID=DP,Number=1,Type=Integer,Description="Total Depth">
##FORMAT=<ID=GT,Number=1,Type=String,Description="Genotype">
#CHROM  POS     ID      REF     ALT     QUAL    FILTER  INFO    FORMAT  Sample1
chr1    100     .       A       G       30      PASS    DP=50   GT      0/1
chr1    200     .       C       T       45      PASS    DP=60   GT      1/1
```

### VCF主要字段说明

| 字段 | 说明 | 示例 |
|------|------|------|
| **CHROM** | 染色体名称 | chr1, chr2, chrX |
| **POS** | 变异位置（1-based） | 100, 1234567 |
| **ID** | 变异ID（通常是dbSNP ID） | rs123456, . |
| **REF** | 参考基因组碱基 | A, ATCG |
| **ALT** | 替代等位基因 | G, T,C (多等位基因) |
| **QUAL** | 质量分数 | 30, 45.2 |
| **FILTER** | 过滤状态 | PASS, LowQual |
| **INFO** | 额外信息字段 | DP=50;AF=0.5 |
| **FORMAT** | 样本格式说明 | GT:DP:GQ |
| **Sample** | 样本基因型数据 | 0/1:30:99 |

### 常见变异类型

1. **SNP (Single Nucleotide Polymorphism)**
   - 单核苷酸多态性
   - 示例：`chr1  100  .  A  G`

2. **Insertion (插入)**
   - 示例：`chr1  200  .  C  CATG`

3. **Deletion (缺失)**
   - 示例：`chr1  300  .  ATCG  A`

4. **MNP (Multiple Nucleotide Polymorphism)**
   - 多核苷酸多态性
   - 示例：`chr1  400  .  AT  GC`

5. **Complex (复杂变异)**
   - 包括结构变异、倒位等

---

## 安装vcflib

### 方法1：使用Conda（推荐）

Conda是最简单的安装方式，适合大多数用户：

```bash
# 安装miniconda（如果还没有）
# 从 https://docs.conda.io/en/latest/miniconda.html 下载安装

# 创建一个新的环境
conda create -n vcflib python=3.8

# 激活环境
conda activate vcflib

# 安装vcflib
conda install -c bioconda vcflib
```

### 方法2：使用Homebrew（macOS和Linux）

```bash
# 安装Homebrew（如果还没有）
# 访问 https://brew.sh/

# 安装vcflib
brew install brewsci/bio/vcflib
```

### 方法3：使用apt（Debian/Ubuntu）

```bash
sudo apt-get update
sudo apt-get install libvcflib-tools libvcflib-dev
```

### 方法4：从源码编译

```bash
# 克隆仓库（递归克隆子模块）
git clone --recursive https://github.com/vcflib/vcflib.git
cd vcflib

# 创建构建目录
mkdir -p build && cd build

# 配置cmake
cmake -DCMAKE_BUILD_TYPE=Release -DZIG=OFF -DOPENMP=OFF ..

# 编译
cmake --build .

# 安装
sudo cmake --install .
```

### 验证安装

```bash
# 检查vcffilter是否可用
vcffilter --help

# 检查vcfstats是否可用
vcfstats --help
```

---

## 工具分类概览

vcflib包含70多个工具，按功能分为以下几类：

### 1. 过滤工具 (Filter)

用于根据各种条件过滤VCF记录。

| 工具 | 功能 |
|------|------|
| **vcffilter** | 根据INFO或FORMAT字段过滤变异 |
| **vcfuniq** | 移除重复的变异记录 |
| **vcfuniqalleles** | 移除重复的等位基因 |

### 2. 指标工具 (Metrics)

计算VCF文件的各种质量指标。

| 工具 | 功能 |
|------|------|
| **vcfstats** | 输出VCF文件的统计信息 |
| **vcfcheck** | 验证VCF记录与参考基因组的一致性 |
| **vcfdistance** | 计算到最近变异的距离 |
| **vcfentropy** | 计算侧翼序列的Shannon熵 |
| **vcfhethomratio** | 计算杂合/纯合比率 |
| **vcfhetcount** | 计算杂合等位基因数量 |

### 3. 转换工具 (Transformation)

转换VCF文件的格式或结构。

| 工具 | 功能 |
|------|------|
| **vcf2tsv** | 将VCF转换为制表符分隔的表格格式 |
| **vcf2fasta** | 从VCF生成FASTA序列 |
| **vcfintersect** | VCF文件的交集、并集操作 |
| **vcfcombine** | 合并多个VCF文件 |
| **vcfcat** | 连接VCF文件 |
| **vcfwave** | 使用WFA算法重新比对复杂等位基因 |
| **vcfcreatemulti** | 合并重叠的等位基因为多等位基因记录 |
| **vcfleftalign** | 左对齐indel |
| **vcfbreakmulti** | 将多等位基因记录拆分为多行 |
| **vcfkeepsamples** | 保留指定样本 |
| **vcfremovesamples** | 移除指定样本 |

### 4. 统计工具 (Statistics)

群体遗传学统计和分析。

| 工具 | 功能 |
|------|------|
| **wcFst** | 计算Weir & Cockerham's Fst |
| **pFst** | 计算概率Fst |
| **bFst** | 计算贝叶斯Fst |
| **iHS** | 计算积分单倍型分数 |
| **popStats** | 计算群体遗传统计量 |
| **sequenceDiversity** | 计算序列多样性(pi和eHH) |

### 5. 基因型工具 (Genotype)

处理和分析基因型信息。

| 工具 | 功能 |
|------|------|
| **vcfgenotypes** | 输出人类可读的基因型 |
| **vcfglxgt** | 使用最大似然基因型 |
| **vcfgeno2alleles** | 将基因型索引转换为字面等位基因 |
| **vcfgeno2haplo** | 将基因型转换为单倍型 |

---

## 常用工具详解

### 1. vcffilter - 变异过滤

**vcffilter** 是最常用的工具之一，用于根据各种条件过滤VCF文件。

#### 基本语法

```bash
vcffilter [选项] <vcf文件>
```

#### 常用参数

| 参数 | 说明 |
|------|------|
| `-f, --info-filter` | 基于INFO字段过滤 |
| `-g, --genotype-filter` | 基于基因型字段过滤 |
| `-s, --filter-sites` | 过滤整个记录，而不仅是等位基因 |
| `-v, --invert` | 反转过滤条件 |
| `-o, --or` | 使用逻辑OR组合多个过滤条件 |
| `-r, --region` | 指定基因组区域 |

#### 过滤操作符

- `=` 等于
- `!` 不等于
- `<` 小于
- `>` 大于
- `|` 或
- `&` 且

#### 使用场景和示例

**场景1：过滤低质量变异**

```bash
# 保留QUAL > 30的变异
vcffilter -f "QUAL > 30" input.vcf > filtered.vcf

# 保留深度 > 10的变异
vcffilter -f "DP > 10" input.vcf > filtered.vcf
```

**场景2：过滤等位基因频率**

```bash
# 保留常见变异（AF > 0.05）
vcffilter -f "AF > 0.05" input.vcf > common_variants.vcf

# 保留稀有变异（AF < 0.01）
vcffilter -f "AF < 0.01" input.vcf > rare_variants.vcf
```

**场景3：组合多个过滤条件**

```bash
# 同时满足多个条件（AND）
vcffilter -f "QUAL > 30" -f "DP > 10" input.vcf > filtered.vcf

# 满足任一条件（OR）
vcffilter -o -f "QUAL > 30" -f "DP > 50" input.vcf > filtered.vcf
```

**场景4：基因型过滤**

```bash
# 保留纯合突变（GT = 1/1 或 1|1）
vcffilter -g "GT = 1|1" input.vcf > homozygous.vcf

# 保留杂合位点（GT = 0/1）
vcffilter -g "GT = 0/1" input.vcf > heterozygous.vcf
```

**场景5：反向过滤**

```bash
# 移除低质量变异
vcffilter -v -f "QUAL < 20" input.vcf > high_quality.vcf
```

---

### 2. vcfstats - 统计分析

**vcfstats** 用于计算VCF文件的各种统计信息。

#### 基本语法

```bash
vcfstats [选项] <vcf文件>
```

#### 常用参数

| 参数 | 说明 |
|------|------|
| `-r, --region` | 指定统计的区域 |
| `-a, --add-info` | 将统计信息添加到VCF的INFO字段 |
| `-t, --add-type` | 仅添加变异类型信息 |
| `-l, --no-length-frequency` | 不输出长度频率谱 |

#### 输出信息

vcfstats会输出以下统计信息：

- 总变异数
- SNP数量
- Indel数量
- MNP数量
- 复杂变异数量
- Ti/Tv比率（转换/颠换比率）
- Indel长度分布

#### 使用场景和示例

**场景1：快速查看VCF统计信息**

```bash
vcfstats input.vcf
```

输出示例：
```
Total number of variants: 10000
SNPs: 8500
Indels: 1200
MNPs: 200
Complex: 100
Ts/Tv ratio: 2.1
```

**场景2：添加变异类型到VCF**

```bash
# 在INFO字段中添加type=snp等标签
vcfstats -t input.vcf > annotated.vcf
```

**场景3：特定区域统计**

```bash
# 统计chr1:1000000-2000000区域
vcfstats -r chr1:1000000-2000000 input.vcf.gz
```

---

### 3. vcfintersect - 集合运算

**vcfintersect** 用于VCF文件的交集、并集和差集操作。

#### 基本语法

```bash
vcfintersect [选项] [vcf文件]
```

#### 常用参数

| 参数 | 说明 |
|------|------|
| `-b, --bed` | 使用BED文件定义区域 |
| `-i, --intersect-vcf` | 计算与另一个VCF的交集 |
| `-u, --union-vcf` | 计算与另一个VCF的并集 |
| `-v, --invert` | 反向选择（差集） |
| `-r, --reference` | 参考基因组（与-i和-u一起使用） |
| `-w, --window-size` | 比较窗口大小（默认30bp） |
| `-t, --tag` | 给匹配记录添加标签 |

#### 使用场景和示例

**场景1：提取特定区域的变异**

```bash
# 使用BED文件定义目标区域
vcfintersect -b targets.bed input.vcf > target_variants.vcf
```

**场景2：比较两个VCF文件（交集）**

```bash
# 找出同时在两个VCF中的变异
vcfintersect -i file2.vcf -r reference.fa file1.vcf > intersection.vcf
```

**场景3：找出差异变异（差集）**

```bash
# 找出在file1中但不在file2中的变异
vcfintersect -v -i file2.vcf -r reference.fa file1.vcf > unique_to_file1.vcf
```

**场景4：标记重叠变异**

```bash
# 给与file2重叠的变异添加标签
vcfintersect -t OVERLAPS -i file2.vcf -r reference.fa file1.vcf > tagged.vcf
```

---

### 4. vcfwave - 复杂变异简化

**vcfwave** 是vcflib的明星工具，使用wavefront算法重新比对复杂等位基因，简化VCF表示。

#### 核心功能

- 使用BiWFA（双向波前算法）重新比对REF和ALT序列
- 将复杂的重叠等位基因分解为更简单的原始等位基因
- 处理插入、缺失、倒位和嵌套序列
- 特别适用于长读段测序和泛基因组分析

#### 基本语法

```bash
vcfwave [选项] [vcf文件]
```

#### 常用参数

| 参数 | 说明 |
|------|------|
| `-p, --wf-params` | WFA参数（默认：0,19,39,3,81,1） |
| `-f, --tag-parsed` | 标记分解记录的源位置（默认：ORIGIN） |
| `-L, --max-length` | 不处理超过此长度的REF或ALT |
| `-t, --threads` | 使用的线程数 |
| `--quiet` | 不显示进度条 |

#### 使用场景和示例

**场景1：简化复杂变异**

```bash
# 基本用法
vcfwave input.vcf > simplified.vcf
```

**场景2：设置最大长度限制**

```bash
# 只处理长度 < 1000bp的变异
vcfwave -L 1000 input.vcf > simplified.vcf
```

**场景3：多线程处理**

```bash
# 使用4个线程
vcfwave -t 4 input.vcf > simplified.vcf
```

**场景4：与vcfcreatemulti配合使用（推荐工作流）**

```bash
# 完整的复杂变异处理流程
vcfwave -L 10000 input.vcf | \
  bcftools norm -m- | \
  vcfcreatemulti > final.vcf
```

#### 实例：复杂区域简化

输入（复杂的多等位基因）：
```
chr4  10158243  .  ACCCCCACCCCCACC  ACC,AC,ACCCCCACCCCCAC,ACCCCCACC
```

输出（分解为多个简单记录）：
```
chr4  10158244  .  CCCCCACCCCCAC   C     # 12bp缺失
chr4  10158244  .  CCCCCACCCCCACC  C     # 13bp缺失
chr4  10158245  .  CCCCACCCCCACC   C     # 12bp缺失
chr4  10158251  .  CCCCACC         C     # 6bp缺失
chr4  10158256  .  CC              C     # 1bp缺失
```

---

### 5. vcf2tsv - 格式转换

**vcf2tsv** 将VCF转换为易于处理的制表符分隔格式。

#### 基本语法

```bash
vcf2tsv [-n null_string] [-g] [vcf文件]
```

#### 常用参数

| 参数 | 说明 |
|------|------|
| `-n` | 用于替换空值的字符串 |
| `-g` | 输出每个样本一行，包含基因型信息 |

#### 使用场景和示例

**场景1：转换为表格格式（按等位基因）**

```bash
vcf2tsv input.vcf > output.tsv
```

**场景2：转换为表格格式（按样本基因型）**

```bash
# 每个样本一行，包含基因型信息
vcf2tsv -g input.vcf > genotypes.tsv
```

**场景3：处理缺失值**

```bash
# 使用"NA"替换空值
vcf2tsv -n "NA" input.vcf > output.tsv
```

**场景4：结合其他工具进行分析**

```bash
# 转换后使用awk进行过滤
vcf2tsv input.vcf | awk '$6 > 30' > high_quality.tsv
```

---

### 6. vcfleftalign - 左对齐

**vcfleftalign** 将indel和复杂变异左对齐到最左端位置。

#### 为什么需要左对齐？

在重复序列区域，同一个indel可能有多种表示方式。左对齐确保所有变异使用一致的位置表示。

示例：
```
# 未左对齐
ATTTTT  ->  A-TTTT  (位置100)
ATTTTT  ->  AT-TTT  (位置101)
ATTTTT  ->  ATT-TT  (位置102)

# 左对齐后都是
ATTTTT  ->  A-TTTT  (位置100)
```

#### 基本语法

```bash
vcfleftalign [选项] [vcf文件]
```

#### 常用参数

| 参数 | 说明 |
|------|------|
| `-r, --reference` | 参考基因组文件（必需） |
| `-w, --window` | 对齐窗口大小（默认150bp） |

#### 使用场景和示例

**场景1：标准化VCF文件**

```bash
vcfleftalign -r reference.fa input.vcf > aligned.vcf
```

**场景2：在比较前标准化**

```bash
# 比较两个VCF前先左对齐
vcfleftalign -r ref.fa file1.vcf > file1_aligned.vcf
vcfleftalign -r ref.fa file2.vcf > file2_aligned.vcf
```

---

### 7. vcfcombine - 合并VCF

**vcfcombine** 将多个VCF文件按位置合并。

#### 基本语法

```bash
vcfcombine [vcf文件1] [vcf文件2] ... > merged.vcf
```

#### 使用场景和示例

**场景1：合并多个样本**

```bash
# 合并3个单样本VCF
vcfcombine sample1.vcf sample2.vcf sample3.vcf > combined.vcf
```

**场景2：管道操作**

```bash
# 合并并过滤
vcfcombine *.vcf | vcffilter -f "QUAL > 30" > filtered_combined.vcf
```

---

### 8. vcfkeepsamples / vcfremovesamples - 样本管理

这两个工具用于保留或移除指定的样本。

#### 基本语法

```bash
vcfkeepsamples <vcf文件> <样本1> <样本2> ... > output.vcf
vcfremovesamples <vcf文件> <样本1> <样本2> ... > output.vcf
```

#### 使用场景和示例

**场景1：提取特定样本**

```bash
# 只保留sample1和sample2
vcfkeepsamples input.vcf sample1 sample2 > subset.vcf
```

**场景2：移除对照样本**

```bash
# 移除正常对照样本
vcfremovesamples input.vcf normal1 normal2 > cases_only.vcf
```

**场景3：从文件读取样本列表**

```bash
# 创建样本列表文件
echo "sample1" > keep_list.txt
echo "sample2" >> keep_list.txt

# 使用xargs传递样本
vcfkeepsamples input.vcf $(cat keep_list.txt) > subset.vcf
```

---

### 9. 群体遗传学工具

vcflib包含多个群体遗传学统计工具：

#### wcFst - Fst计算

Fst (Fixation Index) 衡量群体间遗传分化程度。

```bash
wcFst --target pop1_samples.txt --background pop2_samples.txt \
      --file input.vcf --type PL > fst.txt
```

**参数说明：**
- `--target`：目标群体样本列表
- `--background`：背景群体样本列表
- `--type`：使用的数据类型（PL=基因型似然，GL=基因型概率，GT=基因型）

**输出解读：**
- Fst值范围：0-1
- 0：群体间无分化
- 1：群体间完全分化
- 负值：可视为0（由于抽样误差）

#### iHS - 选择信号检测

iHS (Integrated Haplotype Score) 用于检测正选择信号。

```bash
iHS --target pop_samples.txt --file input.vcf.gz \
    --region chr1:1000000-2000000 > ihs.txt
```

**输出解读：**
- 极端正值：派生等位基因受选择
- 极端负值：祖先等位基因受选择
- |iHS| > 2：可能的选择信号

---

## 实战案例

### 案例1：VCF质量控制流程

**目标**：从原始VCF中过滤出高质量变异。

```bash
#!/bin/bash

# 步骤1：查看原始统计
echo "=== 原始VCF统计 ==="
vcfstats raw.vcf

# 步骤2：过滤低质量变异
vcffilter -f "QUAL > 30" \
          -f "DP > 10" \
          raw.vcf > step1_filtered.vcf

# 步骤3：左对齐indel
vcfleftalign -r reference.fa \
             step1_filtered.vcf > step2_aligned.vcf

# 步骤4：移除重复
vcfuniq step2_aligned.vcf > step3_unique.vcf

# 步骤5：验证与参考基因组的一致性
vcfcheck -f reference.fa step3_unique.vcf > step4_checked.vcf

# 步骤6：查看最终统计
echo "=== 过滤后VCF统计 ==="
vcfstats step4_checked.vcf

# 步骤7：添加变异类型注释
vcfstats -t step4_checked.vcf > final.vcf

echo "质控完成！输出文件：final.vcf"
```

---

### 案例2：比较两个变异检测工具的结果

**目标**：找出两个变异caller的共同变异和特异性变异。

```bash
#!/bin/bash

REF="reference.fa"
CALLER1="gatk_variants.vcf"
CALLER2="freebayes_variants.vcf"

# 步骤1：标准化两个VCF（左对齐）
echo "标准化VCF..."
vcfleftalign -r $REF $CALLER1 > caller1_aligned.vcf
vcfleftalign -r $REF $CALLER2 > caller2_aligned.vcf

# 步骤2：找出共同变异（交集）
echo "计算交集..."
vcfintersect -i caller2_aligned.vcf -r $REF \
             caller1_aligned.vcf > common_variants.vcf

# 步骤3：找出GATK特有的变异
echo "找出GATK特有变异..."
vcfintersect -v -i caller2_aligned.vcf -r $REF \
             caller1_aligned.vcf > gatk_unique.vcf

# 步骤4：找出FreeBayes特有的变异
echo "找出FreeBayes特有变异..."
vcfintersect -v -i caller1_aligned.vcf -r $REF \
             caller2_aligned.vcf > freebayes_unique.vcf

# 步骤5：统计分析
echo ""
echo "=== 统计结果 ==="
echo "GATK变异总数: $(grep -v '^#' $CALLER1 | wc -l)"
echo "FreeBayes变异总数: $(grep -v '^#' $CALLER2 | wc -l)"
echo "共同变异: $(grep -v '^#' common_variants.vcf | wc -l)"
echo "GATK特有: $(grep -v '^#' gatk_unique.vcf | wc -l)"
echo "FreeBayes特有: $(grep -v '^#' freebayes_unique.vcf | wc -l)"
```

---

### 案例3：提取目标区域并转换格式

**目标**：从全基因组VCF中提取外显子区域的变异并转换为表格。

```bash
#!/bin/bash

# 步骤1：准备输入文件
GENOME_VCF="genome.vcf.gz"  # 需要bgzip压缩和tabix索引
EXON_BED="exons.bed"

# 步骤2：提取外显子区域的变异
echo "提取外显子变异..."
vcfintersect -b $EXON_BED $GENOME_VCF > exon_variants.vcf

# 步骤3：过滤质量
echo "过滤低质量变异..."
vcffilter -f "QUAL > 20" -f "DP > 5" \
          exon_variants.vcf > exon_filtered.vcf

# 步骤4：转换为TSV格式（按等位基因）
echo "转换为表格格式..."
vcf2tsv exon_filtered.vcf > exon_variants.tsv

# 步骤5：转换为TSV格式（按样本基因型）
vcf2tsv -g exon_filtered.vcf > exon_genotypes.tsv

# 步骤6：生成统计报告
echo "生成统计报告..."
vcfstats exon_filtered.vcf > exon_stats.txt

echo ""
echo "=== 处理完成 ==="
echo "外显子变异：exon_variants.vcf"
echo "过滤后变异：exon_filtered.vcf"
echo "表格格式：exon_variants.tsv"
echo "基因型表格：exon_genotypes.tsv"
echo "统计报告：exon_stats.txt"
```

---

### 案例4：群体遗传学分析

**目标**：计算两个群体间的Fst并识别分化区域。

```bash
#!/bin/bash

# 步骤1：准备样本列表
# pop1_samples.txt 包含群体1的样本名
# pop2_samples.txt 包含群体2的样本名

VCF="input.vcf.gz"

# 步骤2：计算Fst
echo "计算Fst..."
wcFst --target pop1_samples.txt \
      --background pop2_samples.txt \
      --file $VCF \
      --type GT > fst_values.txt

# 步骤3：提取高分化位点（Fst > 0.3）
echo "筛选高分化位点..."
awk '$5 > 0.3' fst_values.txt > high_fst.txt

# 步骤4：统计
echo ""
echo "=== Fst分析结果 ==="
echo "总位点数: $(wc -l < fst_values.txt)"
echo "高分化位点数 (Fst>0.3): $(wc -l < high_fst.txt)"
echo "平均Fst: $(awk '{sum+=$5} END {print sum/NR}' fst_values.txt)"

# 步骤5：可视化（需要R）
cat > plot_fst.R << 'EOF'
library(ggplot2)
data <- read.table("fst_values.txt", header=FALSE)
colnames(data) <- c("CHROM", "POS", "TARGET_AF", "BG_AF", "FST")

pdf("fst_plot.pdf", width=10, height=6)
ggplot(data, aes(x=POS, y=FST, color=CHROM)) +
  geom_point(alpha=0.5) +
  geom_hline(yintercept=0.3, linetype="dashed", color="red") +
  theme_bw() +
  labs(title="Fst across genome", x="Position", y="Fst")
dev.off()
EOF

echo "运行R脚本生成图表..."
Rscript plot_fst.R
```

---

### 案例5：处理复杂变异（使用vcfwave）

**目标**：简化泛基因组分析中的复杂变异。

```bash
#!/bin/bash

# 步骤1：使用vcfwave简化复杂变异
echo "运行vcfwave..."
vcfwave -L 10000 -t 4 complex_variants.vcf > wave_output.vcf

# 步骤2：使用bcftools分解多等位基因
echo "分解多等位基因..."
bcftools norm -m- wave_output.vcf > normalized.vcf

# 步骤3：使用vcfcreatemulti重新组合
echo "重新组合重叠等位基因..."
vcfcreatemulti normalized.vcf > final_multi.vcf

# 步骤4：比较前后统计
echo ""
echo "=== 处理前后对比 ==="
echo "原始变异数："
vcfstats complex_variants.vcf | grep "Total number"
echo ""
echo "处理后变异数："
vcfstats final_multi.vcf | grep "Total number"
```

---

## 最佳实践

### 1. 管道操作

vcflib工具设计用于Unix管道，可以高效组合：

```bash
# 示例：过滤、左对齐、去重一条龙
cat input.vcf | \
  vcffilter -f "QUAL > 30" | \
  vcfleftalign -r reference.fa | \
  vcfuniq > output.vcf
```

### 2. 处理大文件

对于大型VCF文件：

```bash
# 使用bgzip压缩
bgzip input.vcf

# 创建tabix索引
tabix -p vcf input.vcf.gz

# 按区域处理
vcffilter -r chr1:1000000-2000000 input.vcf.gz
```

### 3. 并行处理

利用染色体分割进行并行处理：

```bash
#!/bin/bash

# 对每条染色体并行处理
for chr in {1..22} X Y; do
  (
    vcffilter -r chr${chr} input.vcf.gz | \
    vcfleftalign -r reference.fa > chr${chr}_filtered.vcf
  ) &
done
wait

# 合并结果
vcfcat chr*_filtered.vcf > all_filtered.vcf
```

### 4. 数据验证

处理前后都要验证：

```bash
# 处理前
vcfcheck -f reference.fa input.vcf

# 处理后
vcfcheck -f reference.fa output.vcf

# 比较统计
vcfstats input.vcf > input_stats.txt
vcfstats output.vcf > output_stats.txt
diff input_stats.txt output_stats.txt
```

### 5. 保留完整的VCF头信息

```bash
# 确保保留原始注释
vcffilter -f "QUAL > 30" input.vcf | \
  grep -v '^##vcflib' > output.vcf
```

### 6. 日志和可追溯性

```bash
#!/bin/bash

# 记录每一步操作
LOG="analysis.log"

echo "$(date): 开始分析" | tee -a $LOG
vcfstats input.vcf | tee -a $LOG

echo "$(date): 过滤低质量变异" | tee -a $LOG
vcffilter -f "QUAL > 30" input.vcf > filtered.vcf

echo "$(date): 完成" | tee -a $LOG
```

### 7. 错误处理

```bash
#!/bin/bash
set -e  # 遇到错误立即退出
set -u  # 使用未定义变量时报错
set -o pipefail  # 管道中任何命令失败都会导致整个管道失败

vcffilter -f "QUAL > 30" input.vcf > output.vcf || {
    echo "错误：vcffilter失败" >&2
    exit 1
}
```

### 8. 资源管理

```bash
# 检查输入文件是否存在
if [ ! -f "input.vcf" ]; then
    echo "错误：找不到输入文件"
    exit 1
fi

# 检查磁盘空间
SPACE=$(df -k . | tail -1 | awk '{print $4}')
if [ $SPACE -lt 1000000 ]; then
    echo "警告：磁盘空间不足"
fi
```

---

## 常见问题解答

### Q1: vcffilter和bcftools view有什么区别？

**A:**
- **vcffilter**: 提供更灵活的过滤表达式，可以轻松组合多个条件
- **bcftools view**: 功能更全面，处理速度更快，但表达式语法稍复杂

推荐：
- 简单过滤 → vcffilter（语法更直观）
- 复杂操作/大文件 → bcftools（性能更好）

### Q2: 为什么要左对齐？

**A:** 左对齐确保相同的indel在不同分析中有一致的表示，这对于：
- 比较不同caller的结果
- 数据库注释
- 合并多个VCF文件
都是必需的。

### Q3: vcfwave和vcfallelicprimitives的区别？

**A:**
- **vcfallelicprimitives**: 旧工具，已废弃，使用简单的启发式算法
- **vcfwave**: 新工具，使用WFA算法，更准确，可处理更长更复杂的序列

强烈推荐使用**vcfwave**。

### Q4: 如何处理非常大的VCF文件？

**A:** 建议策略：
1. 使用bgzip + tabix进行压缩和索引
2. 按染色体或区域分块处理
3. 使用多线程工具（如vcfwave -t）
4. 考虑使用bcftools配合vcflib

```bash
# 示例：分块处理
for region in $(cat regions.bed); do
  vcffilter -r $region huge.vcf.gz > ${region}_filtered.vcf &
done
wait
```

### Q5: 如何在Python中使用vcflib？

**A:** vcflib提供了Python绑定：

```python
import pyvcflib

# 读取VCF
vcf = pyvcflib.Variant("input.vcf")

# 迭代变异
for variant in vcf:
    print(variant.CHROM, variant.POS, variant.REF, variant.ALT)
```

---

## 工具速查表

| 任务 | 推荐工具 | 示例命令 |
|------|----------|----------|
| 质量过滤 | vcffilter | `vcffilter -f "QUAL > 30"` |
| 统计信息 | vcfstats | `vcfstats input.vcf` |
| 提取区域 | vcfintersect | `vcfintersect -b regions.bed` |
| 格式转换 | vcf2tsv | `vcf2tsv input.vcf > output.tsv` |
| 左对齐 | vcfleftalign | `vcfleftalign -r ref.fa` |
| 简化复杂变异 | vcfwave | `vcfwave -L 10000` |
| 合并VCF | vcfcombine | `vcfcombine file1.vcf file2.vcf` |
| 样本过滤 | vcfkeepsamples | `vcfkeepsamples input.vcf sample1` |
| 去重 | vcfuniq | `vcfuniq input.vcf` |
| Fst计算 | wcFst | `wcFst --target pop1.txt --background pop2.txt` |

---

## 参考资源

### 官方资源

- **GitHub仓库**: https://github.com/vcflib/vcflib
- **文档**: https://github.com/vcflib/vcflib/tree/master/doc
- **发布说明**: https://github.com/vcflib/vcflib/blob/master/RELEASE_NOTES.md

### 相关工具

- **bcftools**: VCF操作的另一个强大工具集
- **VCFtools**: VCF统计和过滤
- **htslib**: SAM/BAM/VCF的C库
- **GATK**: 包含多个VCF处理工具
- **Picard**: Java VCF处理工具

### 学习资源

- **VCF规范**: https://samtools.github.io/hts-specs/VCFv4.2.pdf
- **vcflib论文**: Garrison et al., PLoS Computational Biology (2022)
  - DOI: 10.1371/journal.pcbi.1009123

### 论坛和社区

- **Matrix聊天室**: https://matrix.to/#/#vcflib:matrix.org
- **GitHub Issues**: 报告问题和功能请求
- **Biostars**: 生物信息学问答社区

---

## 引用

如果在研究中使用了vcflib，请引用：

```
Garrison E, Kronenberg ZN, Dawson ET, Pedersen BS, Prins P (2022)
A spectrum of free software tools for processing the VCF variant call format:
vcflib, bio-vcf, cyvcf2, hts-nim and slivar.
PLoS Comput Biol 18(5): e1009123.
https://doi.org/10.1371/journal.pcbi.1009123
```

---

## 版本信息

- **文档版本**: 1.0
- **vcflib版本**: 1.0.13+
- **更新日期**: 2025年12月
- **作者**: vcflib社区

---

## 附录：完整工具列表

### 过滤工具（3个）
1. vcffilter - VCF过滤
2. vcfuniq - 移除重复记录
3. vcfuniqalleles - 移除重复等位基因

### 指标工具（5个）
1. vcfstats - 统计信息
2. vcfcheck - 验证VCF
3. vcfdistance - 变异间距离
4. vcfentropy - Shannon熵
5. vcfhethomratio - 杂合/纯合比
6. vcfhetcount - 杂合计数

### 转换工具（40个）
包括但不限于：
- vcf2tsv, vcf2fasta, vcf2dag
- vcfintersect, vcfcombine, vcfcat
- vcfwave, vcfcreatemulti
- vcfleftalign, vcfbreakmulti
- vcfkeepsamples, vcfremovesamples
- 等等...

### 统计工具（15个）
包括：
- wcFst, pFst, bFst
- iHS, popStats
- sequenceDiversity
- vcfgenotypecompare
- 等等...

### 基因型工具（3个）
1. vcfgenotypes - 输出基因型
2. vcfglxgt - 最大似然基因型
3. vcfgeno2alleles - 基因型转换

完整列表请参考：https://github.com/vcflib/vcflib/tree/master/doc

---

## 总结

vcflib是一个强大而灵活的VCF处理工具集，特别适合：

✅ **日常VCF操作** - 过滤、转换、统计
✅ **复杂变异分析** - vcfwave处理长读段和泛基因组数据
✅ **群体遗传学** - Fst、iHS等统计量
✅ **流程自动化** - Unix管道友好，易于脚本化

**入门建议：**
1. 从vcffilter和vcfstats开始
2. 学习管道操作组合多个工具
3. 逐步尝试复杂功能如vcfwave
4. 参考本指南中的实战案例

**获取帮助：**
- 使用 `工具名 --help` 查看详细帮助
- 访问GitHub查看文档和示例
- 加入Matrix聊天室讨论问题

祝你使用vcflib分析愉快！🧬🔬

---

*本文档由vcflib社区维护和更新。欢迎贡献和反馈！*
