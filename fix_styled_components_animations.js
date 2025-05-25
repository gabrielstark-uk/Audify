// Fix styled-components animation issues
const fs = require('fs');
const path = require('path');

// Helper function to find React files recursively
function findReactFiles(dir, fileList = []) {
  const files = fs.readdirSync(dir);

  files.forEach(file => {
    const filePath = path.join(dir, file);
    const stat = fs.statSync(filePath);

    if (stat.isDirectory()) {
      findReactFiles(filePath, fileList);
    } else if (
      file.endsWith('.jsx') || 
      file.endsWith('.js') && 
      !file.includes('node_modules') &&
      !file.includes('dist')
    ) {
      fileList.push(filePath);
    }
  });

  return fileList;
}

// Fix keyframe animation issues in styled-components
function fixKeyframesIssues(filePath) {
  try {
    let content = fs.readFileSync(filePath, 'utf8');
    let modified = false;

    // Check if styled-components is imported and if css is missing
    if (content.includes('styled-components') && content.includes('keyframes')) {
      if (!content.includes('{ keyframes, css }') && !content.includes(', css }')) {
        // Add css to imports
        content = content.replace(
          /import styled(.*?)from 'styled-components'/g,
          (match, group) => {
            if (group.includes('keyframes')) {
              return match.replace('keyframes', 'keyframes, css');
            } else {
              return match.replace('styled', 'styled, { keyframes, css }');
            }
          }
        );
        modified = true;
      }

      // Fix direct keyframe interpolation in template literals
      const keyframeInterpolationPattern = /animation:([^;]*)\${([^}]*)};/g;
      if (keyframeInterpolationPattern.test(content)) {
        content = content.replace(
          keyframeInterpolationPattern,
          (match, prefix, keyframeVar) => {
            // Don't modify if it's already wrapped with css
            if (!match.includes('css`')) {
              return `animation: \${css\`\${${keyframeVar}}\`};`;
            }
            return match;
          }
        );
        modified = true;
      }

      // Fix animation in props pattern
      const propAnimationPattern = /animation: \${([^}]*) /g;
      if (propAnimationPattern.test(content)) {
        content = content.replace(
          propAnimationPattern,
          (match, propExpr) => {
            // Don't modify if it's already wrapped with css
            if (!match.includes('css`')) {
              return `animation: \${css\`\${${propExpr}}\`} `;
            }
            return match;
          }
        );
        modified = true;
      }

      // Fix animation properties using the props pattern with css helper
      const animationPropPattern = /\${props => props\.[a-zA-Z]+ && `animation: \${([^}]+)}`}/g;
      if (animationPropPattern.test(content)) {
        content = content.replace(
          animationPropPattern,
          (match, keyframeVar) => {
            return match.replace(
              `animation: \${${keyframeVar}}`,
              `animation: \${css\`\${${keyframeVar}}\`}`
            );
          }
        );
        modified = true;
      }

      // Fix by converting inline animation props to css prop pattern
      const inlineAnimationPattern = /\${props => props\.([a-zA-Z]+) && `animation: \${([^}]+)} /g;
      if (inlineAnimationPattern.test(content)) {
        content = content.replace(
          inlineAnimationPattern,
          (match, propName, keyframeVar) => {
            return `\${props => props.${propName} && css\`
    animation: \${${keyframeVar}} `;
          }
        );
        modified = true;
      }

      // Safer pattern for animation props using css helper
      content = content.replace(
        /\${props => props\.([a-zA-Z]+) && (.*?)animation:(.*?)\${([^}]+)}(.*?)}/g,
        (match, propName, prefix, animPrefix, keyframeVar, suffix) => {
          if (!match.includes('css`')) {
            return `\${props => props.${propName} && css\`
    ${prefix}animation:${animPrefix}\${${keyframeVar}}${suffix}
  \`}`;
          }
          return match;
        }
      );

      // Save the file if modifications were made
      if (modified) {
        fs.writeFileSync(filePath, content, 'utf8');
        console.log(`Fixed keyframe issues in: ${filePath}`);
      }
    }
  } catch (error) {
    console.error(`Error processing ${filePath}:`, error);
  }
}

// Find all React files in the project
const frontendDir = path.join(__dirname, 'frontend', 'react', 'src');
if (fs.existsSync(frontendDir)) {
  const reactFiles = findReactFiles(frontendDir);

  // Process each file
  reactFiles.forEach(file => {
    fixKeyframesIssues(file);
  });

  console.log(`\nChecked ${reactFiles.length} files for styled-components animation issues.`);
} else {
  console.error(`Frontend directory not found: ${frontendDir}`);
}