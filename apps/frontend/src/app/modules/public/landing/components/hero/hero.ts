import { ChangeDetectionStrategy, Component } from '@angular/core';
import { TranslatePipe } from '@ngx-translate/core';
import { NzIconModule } from 'ng-zorro-antd/icon';

interface Highlight {
  icon: string;
  key: string;
}

@Component({
  selector: 'app-hero',
  imports: [NzIconModule, TranslatePipe],
  templateUrl: './hero.html',
  styleUrl: './hero.scss',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class Hero {
  protected readonly highlights: readonly Highlight[] = [
    { icon: 'experiment', key: 'landing.highlights.evidence' },
    { icon: 'safety-certificate', key: 'landing.highlights.proven' },
    { icon: 'line-chart', key: 'landing.highlights.realtime' },
  ];
}
